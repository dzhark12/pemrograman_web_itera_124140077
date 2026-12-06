# Identitas

**Nama:** Dzaky Faris Alfaqih  
**NIM:** 124140077

Aplikasi ini berisi REST API Pyramid untuk mengelola customer dan order. Frontend React/Vite untuk API produk tersedia sebagai materi bonus di `products-frontend`.

## Relasi Model

`Customer` memiliki banyak `Order` (one-to-many). Setiap `Order` terhubung ke satu customer melalui foreign key `customer_id`. Penghapusan customer menghapus order terkait.

## Prasyarat

- Python dan Node.js/npm
- PostgreSQL aktif

## Instalasi Backend

Buka PowerShell di folder `dzakyfarisalfaqih_124140077_pertemuan7`:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Konfigurasikan koneksi database di `products_api\.env`. Buat file tersebut dan isi:

```dotenv
DB_USER=postgres
DB_PASSWORD=ganti_dengan_password_postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=products_api_db
```

Buat database PostgreSQL `products_api_db` (atau nama yang ditetapkan pada `DB_NAME`) sebelum menjalankan migrasi.

## Migrasi Database

Dari folder pengumpulan:

```powershell
Push-Location .\products_api
..\venv\Scripts\Activate.ps1
python -m alembic -c development.ini upgrade head
Pop-Location
```

Untuk memeriksa revision yang aktif:

```powershell
Push-Location .\products_api
..\venv\Scripts\Activate.ps1
python -m alembic -c development.ini current
Pop-Location
```

## Menjalankan Backend

Dari folder pengumpulan:

```powershell
Push-Location .\products_api
..\venv\Scripts\Activate.ps1
python -m pserve development.ini --reload
```

Server berjalan di `http://localhost:6543`. Endpoint utama:

| Resource | Collection | Detail |
|---|---|---|
| Customer | `/api/v1/customers` | `/api/v1/customers/{id}` |
| Order | `/api/v1/orders` | `/api/v1/orders/{id}` |

Setiap collection mendukung `GET` (daftar) dan `POST` (buat). Endpoint detail mendukung `GET` (detail), `PUT` (ubah), dan `DELETE` (hapus).

## Menjalankan Tes

Dari folder pengumpulan:

```powershell
Push-Location .\products_api
..\venv\Scripts\Activate.ps1
python -m pytest -q tests\test_customers.py tests\test_orders.py
Pop-Location
```

Tes tersebut menggunakan database pengujian dan mencakup operasi CRUD, validasi, serta relasi customer-order.

## Frontend Bonus (React/Vite)

Biarkan backend berjalan, lalu buka terminal PowerShell kedua di folder pengumpulan:

```powershell
Push-Location .\products-frontend
npm install
npm run dev
```

Buka URL yang ditampilkan Vite (biasanya `http://localhost:5173`). Frontend bonus saat ini terhubung ke endpoint produk di `http://localhost:6543/api/v1`.
