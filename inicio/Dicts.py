# Representa dados como JSON (o que o Angular vai consumir)
usuario = {
    "id": 1,
    "nome": "Thales",
    "idade": 17,
    "linguagens": ["Python", "TypeScript", "React"],
    "ativo": True
}

print(usuario["nome"])
print(usuario.get("cidade", "Não informado"))   # evita erro se a chave não
'existir'

usuario["curso"] = "Desenvolvimento de Sistemas"   # adiciona/atualiza
usuario.update({"idade": 18})                      # atualiza vários campos

# Iterando (muito comum em APIs)
for chave, valor in usuario.items():
    print(f"{chave}: {valor}")
