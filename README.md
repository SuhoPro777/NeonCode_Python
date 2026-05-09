# NeonCode 💻

Barcha dasturlash tillarida kod yoza oladigan AI kutubxona.

## Kalit so'zlar
`code`, `generate`, `python`, `javascript`, `java`, `run`, `execute`, `convert`, `language`, `programming`

## O'rnatish
```bash
pip install git clone https://github.com/SuhoPro777/NeonCode_Python.git
```

## Ishlatish

```python
from NeonCode import NeonCode

coder = NeonCode(default_lang="python")

# Kod generatsiya qilish
result = coder.generate("Foydalanuvchi ro'yxatxatdan o'tish funksiyasi", language="python")
print(result["code"])

# Kodni ishga tushurish
run_result = coder.run('print("Hello from NeonCode!")', language="python")
print(run_result["output"])

# Tillar ro'yxati
print(coder.languages())

# Konvertatsiya
js_code = "function add(a, b) { return a + b; }"
py_code = coder.convert(js_code, from_lang="javascript", to_lang="python")
print(py_code)
```

## Real misol

```python
from NeonCode import NeonCode

nc = NeonCode()

# REST API endpoint generatsiya
api = nc.generate(
    description="GET /users endpoint - foydalanuvchilar ro'yxati",
    language="python",
    style="clean"
)

print(f"Til: {api['language']}")
print(f"Qatorlar soni: {api['lines']}")
print(api['code'])

# Darhol ishga tushirish
test = nc.run(api['code'])
print(f"Muvaffaqiyat: {test['success']}")
```
