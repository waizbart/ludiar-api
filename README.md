# Ludiar API

API Django para gerenciar conteúdo de Realidade Aumentada (AR) vinculado a livros físicos via QR codes.

## 🚀 Setup Rápido

```bash
# Instalar dependências
pip install -r requirements.txt

# Configurar banco de dados
python manage.py makemigrations
python manage.py migrate

# Criar superusuário
python manage.py createsuperuser

# Rodar servidor
python manage.py runserver
```

Acesse:

- **Admin**: <http://127.0.0.1:8000/admin/>
- **API**: <http://127.0.0.1:8000/v1/resolve/{code}/>

## 📦 Modelos

- **Book**: Livros físicos
- **Page**: Páginas de cada livro
- **ARObject**: Objetos 3D com uploads de arquivos (GLB, USDZ, ícone, áudio)
- **PageObject**: Vincula objetos AR a páginas
- **PageQRCode**: QR codes que apontam para páginas

## 🔌 API Principal

### GET `/v1/resolve/{code}/`

Resolve um QR code e retorna manifesto AR com URLs completas dos assets.

**Exemplo de resposta:**

```json
{
  "book": {"id": 1, "title": "Sistema Solar"},
  "page": {"id": 101, "number": 7, "title": "Os Planetas"},
  "objects": [
    {
      "id": 201,
      "slug": "spinning-planet",
      "name": "Planeta Giratório",
      "assets": {
        "glb": "http://127.0.0.1:8000/media/objects/models/planeta.glb",
        "usdz": "http://127.0.0.1:8000/media/objects/models/planeta.usdz",
        "icon": "http://127.0.0.1:8000/media/objects/icons/planeta.png",
        "audio": "http://127.0.0.1:8000/media/objects/audio/space.mp3"
      }
    }
  ],
  "cache_ttl_sec": 86400,
  "version": "1.0.0"
}
```

**Status:**

- `200` - QR code válido
- `404` - QR code não encontrado/inativo
- `410` - QR code expirado

## 📤 Upload de Assets

Via admin Django em `/admin/content/arobject/`:

- **GLB File**: Modelo 3D para Android/Web (`.glb`)
- **USDZ File**: Modelo 3D para iOS (`.usdz`)
- **Icon**: Preview do objeto (`.jpg`, `.png`, `.webp`)
- **Audio File**: Som opcional (`.mp3`, `.wav`, `.ogg`)

Os arquivos são salvos em `media/objects/`.

## 📁 Estrutura

```
ludiar-api/
├── manage.py
├── ar_api/          # Configurações Django
├── content/         # App principal
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
└── media/           # Uploads (auto-gerado)
    └── objects/
        ├── models/  # GLB e USDZ
        ├── icons/   # Imagens
        └── audio/   # Áudio
```

## 🔧 Stack

- Django 4.2+
- SQLite (desenvolvimento)
- Pillow (processamento de imagens)

## 🚀 Produção

Para produção:

1. Mude `SECRET_KEY` e desative `DEBUG`
2. Configure `ALLOWED_HOSTS`
3. Use PostgreSQL
4. Sirva arquivos media via Nginx/S3
5. Use Gunicorn/uWSGI
6. Configure HTTPS

**Nginx exemplo:**

```nginx
location /media/ {
    alias /path/to/media/;
    expires 1y;
}
```
