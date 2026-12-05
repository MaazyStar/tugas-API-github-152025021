import requests

#mengambil data profil pengguna dari GitHub API
def ambil_user(username):
    url = "https://api.github.com/users/" + username

    try:
        respons = requests.get(url, timeout=10)

        if respons.status_code == 200:
            return respons.json()

        return None

    except requests.RequestException:
        return None


def ambil_repo(username):
    """Mengambil daftar repository publik milik pengguna."""
    url = "https://api.github.com/users/" + username + "/repos"

    try:
        respons = requests.get(url, timeout=10)

        if respons.status_code == 200:
            return respons.json()

        return None

    except requests.RequestException:
        return None

# Menampilkan data profil pengguna
def tampilkan_profil(data):
    print("\n" + "=" * 45)
    print("             GITHUB PROFILE")
    print("=" * 45)
    print(f"Username          : {data.get('login') or '-'}")
    print(f"Nama              : {data.get('name') or '-'}")
    print(f"Repository publik : {data.get('public_repos', 0)}")
    print(f"Followers         : {data.get('followers', 0)}")
    print(f"Following         : {data.get('following', 0)}")
    print(f"Akun dibuat       : {data.get('created_at', '-')}")
    print("=" * 45)


# Menampilkan daftar repository publik milik pengguna
def tampilkan_repo(data_repo):
    """Menampilkan maksimal lima repository pertama."""
    print("\n5 REPOSITORY PERTAMA")
    print("-" * 65)

    if not data_repo:
        print("Pengguna ini belum memiliki repository publik.")
        return

    for nomor, repo in enumerate(data_repo[:5], start=1):
        nama = repo.get("name") or "-"
        bahasa = repo.get("language") or "Tidak diketahui"
        print(f"{nomor}. {nama}")
        print(f"   Bahasa: {bahasa}")


def main():
    print("GITHUB PROFILE VIEWER")
    username = input("Masukkan username GitHub: ").strip()

    if not username:
        print("Username tidak boleh kosong.")
        return

    data_user = ambil_user(username)

    if data_user is None:
        print("User tidak ditemukan atau terjadi masalah koneksi.")
        return

    tampilkan_profil(data_user)

    data_repo = ambil_repo(username)
    if data_repo is None:
        print("\nGagal mengambil daftar repository.")
        return

    tampilkan_repo(data_repo)


if __name__ == "__main__":
    main()
