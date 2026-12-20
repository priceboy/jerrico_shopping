from urllib.parse import quote
from storages.backends.s3 import S3Storage

class SupabasePublicMediaStorage(S3Storage):
    """Write media through Supabase S3 and return public bucket URLs to browsers."""
    def __init__(self, *args, public_url=None, **kwargs):
        self.public_url = public_url or ""
        super().__init__(*args, **kwargs)

    def url(self, name, parameters=None, expire=None, http_method=None):
        base_url = self.public_url.rstrip("/")
        return f"{base_url}/{quote(name.lstrip('/'), safe='/')}"
