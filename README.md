# JERRICO SHOPPING

Django storefront and owner catalogue dashboard. Local development uses SQLite and local media. The deployment configuration uses Vercel Functions, Supabase Postgres, and Supabase Storage for persistent uploads.

## Local setup

Python 3.12 or newer is required.

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py load_demo_catalogue
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000. Owner sign-in is at `/accounts/login/`. The demo catalogue can be removed with `python manage.py remove_demo_content --confirm`.

## Vercel and Supabase deployment

Vercel detects this Django project from `manage.py`. The checked-in `vercel.json` sets the Django ASGI function duration. `STATIC_ROOT` is configured so Vercel can collect static files for its CDN. The database is read from `DATABASE_URL`; if it is missing locally, Django uses SQLite.

Before deploying:

1. Create a dedicated Supabase project for JERRICO SHOPPING. In **Connect**, copy its **Transaction pooler** connection string (port `6543`) into `DATABASE_URL`.
2. In Supabase Storage, create a public bucket named `jerrico-media`. Product images are public catalogue content; the bucket's S3 upload credentials remain server-side only.
3. In **Storage → S3 Configuration**, generate an S3 access key pair. Copy the endpoint and region shown there into the matching `SUPABASE_S3_*` variables below.
4. Add the environment values from `.env.example` to Vercel under **Project → Settings → Environment Variables**. Keep access keys and the database password private. Do not add them to source control or send them in chat.
5. Deploy from the connected Git repository. After setting `DATABASE_URL`, run `python manage.py migrate` against that Supabase project once, then create the owner account with `python manage.py createsuperuser`.

For local work against the hosted database, link the Vercel project and pull its environment values to `.env.local` with `vercel env pull .env.local`. Keep `.env.local` private; it is ignored by Git.

### Environment variables

| Variable | Required | Where to get it |
| --- | --- | --- |
| `SECRET_KEY` | Yes on Vercel | Generate a long random Django secret. Keep it private. |
| `DEBUG` | Yes on Vercel | Set to `false`. |
| `DATABASE_URL` | Yes on Vercel | Supabase **Connect → Transaction pooler** URI; use port `6543`. |
| `ALLOWED_HOSTS` | Optional | Comma-separated custom domains. Vercel deployment hosts are detected automatically. |
| `CSRF_TRUSTED_ORIGINS` | Optional | Comma-separated full `https://` origins for custom domains. Vercel hosts are detected automatically. |
| `SUPABASE_STORAGE_BUCKET` | Yes for persistent uploads | Bucket name, e.g. `jerrico-media`. |
| `SUPABASE_STORAGE_PUBLIC_URL` | Yes for persistent uploads | `https://<project-ref>.supabase.co/storage/v1/object/public/jerrico-media` |
| `SUPABASE_S3_ENDPOINT_URL` | Yes for persistent uploads | Endpoint shown in Supabase S3 Configuration, ending in `/storage/v1/s3`. |
| `SUPABASE_S3_REGION` | Yes for persistent uploads | Region shown beside the S3 endpoint. |
| `SUPABASE_S3_ACCESS_KEY_ID` | Yes for persistent uploads | Server-side S3 access key from Supabase. |
| `SUPABASE_S3_SECRET_ACCESS_KEY` | Yes for persistent uploads | Matching server-side S3 secret from Supabase. |

Do not use a Supabase `service_role` key in the browser. This app uses a server-only S3 key for uploads. The public bucket makes product images readable by their public URLs.

## Notes

- The local demo data is not loaded by migrations. Run `python manage.py load_demo_catalogue` locally to add sample listings. Remove them before launch with `python manage.py remove_demo_content --confirm`.
- Set the store WhatsApp number at Dashboard → Store settings before taking real enquiries.
- Change all production secrets and use the Supabase transaction pooler connection string on Vercel. Uploaded files must use the configured Supabase Storage bucket because Vercel function filesystems are not durable.
