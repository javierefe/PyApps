import clases

persona = clases.Persona()

persona.setNombre("Javier")
persona.setApellidos("Flores")
persona.setAltura("180cm")
persona.setEdad("800 años")

print(f"La persona es: {persona.getNombre()} {persona.getApellidos()}")
print(persona.hablar())
print("---------------------------------------")
informatico = clases.Informatico()

informatico.setNombre("Miguel")
informatico.setApellidos("Flores")

print(f"EL informatico es: {informatico.getNombre()} {informatico.getApellidos()}")
print(informatico.getLenguajes())
print(informatico.caminar())
print(informatico.experiencia)

print("---------------------------------------")

tecnico = clases.TecnicoRedes()
tecnico.setNombre("Manolo")
print(tecnico.auditarRedes, tecnico.getNombre(), tecnico.getLenguajes())
