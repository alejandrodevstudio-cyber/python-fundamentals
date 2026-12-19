
"""Module 01 — Independent Practice Exercises."""


# Exercise 1
# Create three variables:
# name = your name
# age = 30
# is_developer = True
# Print their values and data types.


# Exercise 2
# Convert the following value to an integer.

number = "250"


# Exercise 3
# Convert the following value to a float.

price = "19.95"


# Exercise 4
# Convert the following integer to a string.

quantity = 150


# Exercise 5
# Predict and print the Boolean conversion of each value.

value_1 = 0
value_2 = 25
value_3 = ""
value_4 = "False"
value_5 = None


# Exercise 6
# Swap the values of a and b without using
# an additional variable.

a = 100
b = 200


# Exercise 7
# Calculate the total price.
# The result must be a numerical value.

product_price = "24.99"
units = "3"


# Exercise 8
# Create a dictionary containing the following variables.

employee_name = "John"
employee_age = 28
employee_salary = 2500.50
employee_active = True


# Exercise 9
# Predict the result of the following expression.
# Explain why Python returns that result.

result = int(15.99)


# Exercise 10
# Write a function called convert_temperature.
# It must receive a temperature in Celsius
# and return the temperature in Fahrenheit.
#
# Formula: Fahrenheit = Celsius * 9 / 5 + 32
```

No rellenaremos todavía `solutions/01_variables_and_types.py`. Primero corregiremos tus respuestas y después incorporaremos las soluciones.

# 5. Ejecutar las primeras pruebas automatizadas

Guarda todos los archivos con `Ctrl + K`, seguido de `S`.

Ejecuta:

```powershell
py -m unittest discover -s tests -v
```

El resultado esperado es:

<box background="#161b22" theme="dark" padding={3} radius="md">
  <text color="#7ee787" preserveWhitespace={true} size="sm">-----------------------------
Ran 25 tests

OK</text>
</box>

# 6. Seguimiento de Python Fundamentals

<box background="#0d1226" theme="dark" radius="xl" padding={4} gap={3}>
  <caption color="#55e6e2">ALEDEV / PROJECT 05</caption>
  <title color="#ffffff" size="2xl">PYTHON FUNDAMENTALS</title>
  <caption color="#a78bfa">MODULE 01 — VARIABLES AND DATA TYPES</caption>
  <grid columns={2} gap={2}>
    {#each [{v:"8",t:"Reusable Functions"},{v:"25",t:"Automated Tests Written"},{v:"10",t:"Practice Exercises"},{v:"20",t:"Planned Modules"}] as r}
      <grid-item>
        <box background="#19243d" radius="md" padding={3}>
          <title color="#55e6e2" size="2xl">{r.v}</title>
          <caption color="#bbc9e7">{r.t}</caption>
        </box>
      </grid-item>
    {/each}
  </grid>
  {#each [{t:"Repository Architecture",ok:true},{t:"Project Configuration",ok:true},{t:"Module 01 Implementation",ok:false},{t:"Automated Test Verification",ok:false},{t:"Independent Practice",ok:false},{t:"Exercise Review",ok:false},{t:"Initial Release",ok:false}] as r}
    <row>
      <icon name={r.ok?"check-circle":"circle"} color={r.ok?"#55e6e2":"#66758e"}/>
      <text color="#ffffff" size="sm">{r.t}</text>
    </row>
  {/each}
</box>

He elegido comenzar con 25 pruebas, incluyendo conversiones inválidas y valores booleanos, para introducir buenas prácticas desde el primer módulo. Las pruebas todavía no están verificadas en tu entorno. Las funciones de ejemplo tienen un propósito didáctico y no incorporan toda la validación que exigiría una aplicación de producción.

**Primero ejecuta las 25 pruebas automatizadas y envíame el resultado.** Después resolverás los diez ejercicios sin ayuda de Copilot, los corregiremos y continuaremos con el módulo 02.