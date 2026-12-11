"""Programa do perfil de Luciano Alves Bucci (GitHub Luciano47).

Resume a conta: total de repositórios, linguagens e projetos de segurança.
Rode com: python3 perfil_programa.py          (demonstração)
          python3 perfil_programa.py --teste  (autoteste)
"""

import sys

CONTA = {
    "nome": "Luciano Alves Bucci",
    "github": "https://github.com/Luciano47",
    "total_repositorios": 88,
    "linguagens": ["Python", "PHP", "C++", "Java", "JavaScript", "HTML/CSS"],
    "projetos_seguranca": [
        ("analisador-logs-seguranca", "Python",
         "trilha de segurança de dados + ciência de dados em 6 passos"),
        ("seguran-a-PHP", "PHP",
         "analisador de segurança de código PHP com nota de 0 a 100"),
        ("vulnerabilidade-php", "PHP",
         "varredura de vulnerabilidades em projetos PHP"),
        ("php-security-scanner", "PHP",
         "auditoria estática por severidade com relatório JSON"),
        ("vacina-injecao-consulta-usuarios", "PHP",
         "consulta segura com PDO e placeholders contra injeção SQL"),
        ("prevenir-bypass-automacao", "PHP",
         "login seguro com password_hash e limite de tentativas"),
        ("monitor-integridade-arquivos-cpp", "C++",
         "monitor de integridade de arquivos com SHA-256"),
        ("rate-limiter-autenticacao-cpp", "C++",
         "limite de tentativas de login contra força bruta"),
        ("sinalizador-conexao-banco-exposto-cpp", "C++",
         "detecta banco de dados exposto fora do localhost"),
    ],
}


def projetos_por_linguagem(conta):
    contagem = {}
    for _, linguagem, _ in conta["projetos_seguranca"]:
        contagem[linguagem] = contagem.get(linguagem, 0) + 1
    return contagem


def montar_resumo(conta):
    linhas = [
        f"Olá, eu sou {conta['nome']} 👋",
        f"GitHub: {conta['github']}",
        f"Repositórios na conta: {conta['total_repositorios']}",
        "Linguagens: " + " · ".join(conta["linguagens"]),
        "",
        "🔐 Projetos de segurança em destaque:",
    ]
    for nome, linguagem, descricao in conta["projetos_seguranca"]:
        linhas.append(f"  - {nome} ({linguagem}): {descricao}")
    contagem = projetos_por_linguagem(conta)
    resumo = ", ".join(f"{ling}: {qtd}" for ling, qtd in sorted(contagem.items()))
    linhas += ["", f"Projetos de segurança por linguagem: {resumo}"]
    return "\n".join(linhas)


def teste():
    assert CONTA["total_repositorios"] == 88
    assert CONTA["github"].endswith("Luciano47")
    contagem = projetos_por_linguagem(CONTA)
    assert contagem["PHP"] == 5, contagem
    assert contagem["C++"] == 3, contagem
    assert contagem["Python"] == 1, contagem
    resumo = montar_resumo(CONTA)
    assert "Luciano Alves Bucci" in resumo
    assert "analisador-logs-seguranca" in resumo
    print("OK - perfil_programa.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        teste()
    else:
        print(montar_resumo(CONTA))
