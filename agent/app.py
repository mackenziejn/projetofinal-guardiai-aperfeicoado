import hashlib
import hmac
import secrets
import sqlite3

_ALGORITMO_HASH = "pbkdf2_sha256"
_ITERACOES_PBKDF2 = 600_000
_MAX_SENHA_BYTES = 1_024
_MAX_USUARIO_CHARS = 256
_MAX_HASH_CHARS = 256


def _codificar_senha(senha: str):
    """Codifica senhas dentro do limite, rejeitando entradas inválidas."""
    if not isinstance(senha, str) or not senha or len(senha) > _MAX_SENHA_BYTES:
        return None

    try:
        senha_bytes = senha.encode("utf-8")
    except UnicodeEncodeError:
        return None

    if len(senha_bytes) > _MAX_SENHA_BYTES:
        return None
    return senha_bytes


def criar_hash_senha(senha: str) -> str:
    """Gera um hash PBKDF2 com salt aleatório para armazenar no banco."""
    senha_bytes = _codificar_senha(senha)
    if senha_bytes is None:
        raise ValueError("A senha deve ter entre 1 e 1024 bytes em UTF-8.")

    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        senha_bytes,
        salt,
        _ITERACOES_PBKDF2,
        dklen=32,
    )
    return f"{_ALGORITMO_HASH}${_ITERACOES_PBKDF2}${salt.hex()}${digest.hex()}"


# Hash descartável usado quando o usuário não existe, para que o tempo de
# resposta seja parecido nos dois casos (evita enumeração de usuários).
# Precisa ficar DEPOIS de criar_hash_senha, que é a função que o gera.
_HASH_FALSO = criar_hash_senha("senha-descartavel")


def _verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Valida hashes PBKDF2 no formato produzido por criar_hash_senha."""
    senha_bytes = _codificar_senha(senha)
    if senha_bytes is None or not isinstance(hash_armazenado, str):
        return False
    if len(hash_armazenado) > _MAX_HASH_CHARS:
        return False

    try:
        algoritmo, iteracoes_texto, salt_hex, digest_hex = hash_armazenado.split("$")
        iteracoes = int(iteracoes_texto)
        salt = bytes.fromhex(salt_hex)
        digest_esperado = bytes.fromhex(digest_hex)
    except (AttributeError, ValueError):
        return False

    if (
        algoritmo != _ALGORITMO_HASH
        or not 100_000 <= iteracoes <= 2_000_000
        or not 16 <= len(salt) <= 64
        or len(digest_esperado) != 32
    ):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        senha_bytes,
        salt,
        iteracoes,
        dklen=32,
    )
    return hmac.compare_digest(digest_calculado, digest_esperado)


def fazer_login(
    usuario: str,
    senha: str,
    caminho_banco: str = "banco_de_dados.db",
) -> str:
    """Autentica com hash de senha e consulta SQL parametrizada.

    A coluna usuarios.password deve conter hashes gerados por
    criar_hash_senha; senhas em texto puro não são aceitas.
    caminho_banco deve ser uma configuração confiável da aplicação, nunca
    um valor fornecido diretamente pelo usuário.
    """
    if (
        not isinstance(usuario, str)
        or not usuario
        or len(usuario) > _MAX_USUARIO_CHARS
        or _codificar_senha(senha) is None
    ):
        return "Acesso Negado."

    query = """
        SELECT password
        FROM usuarios
        WHERE username = ?
        LIMIT 1
    """

    conexao = sqlite3.connect(caminho_banco)
    try:
        resultado = conexao.execute(query, (usuario,)).fetchone()
    finally:
        conexao.close()

    # Sempre calcula um hash, mesmo se o usuário não existir.
    hash_banco = resultado[0] if resultado else _HASH_FALSO
    valido = _verificar_senha(senha, hash_banco)
    return "Acesso Permitido!" if (resultado and valido) else "Acesso Negado."
