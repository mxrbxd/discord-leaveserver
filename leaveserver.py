import os
import requests
import json
import datetime
import time
from colorama import init, Fore, Style

# Renkleri etkinleştir
init()

def print_ascii_art():
    art = f"""
{Fore.RED}
███╗   ███╗ ██████╗ ██████╗ ██████╗ ██╗██████╗ 
████╗ ████║██╔═══██╗██╔══██╗██╔══██╗██║██╔══██╗
██╔████╔██║██║   ██║██████╔╝██████╔╝██║██║  ██║
██║╚██╔╝██║██║   ██║██╔══██╗██╔══██╗██║██║  ██║
██║ ╚═╝ ██║╚██████╔╝██║  ██║██║  ██║██║██████╔╝
╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═════╝ 
{Style.RESET_ALL}
    """
    print(art)

def get_user_info(token):
    headers = {
        'Authorization': token,
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.get('https://discord.com/api/v9/users/@me', headers=headers)
        response.raise_for_status()
        user_data = response.json()
        return user_data
    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}Hata: {e}{Style.RESET_ALL}")
        return None

def get_guilds(token):
    # Token formatını kontrol et ve düzelt
    if not token.startswith('Bot ') and not token.startswith('Bearer '):
        # User token için herhangi bir prefix olmamalı
        auth_token = token
    else:
        auth_token = token
    
    headers = {
        'Authorization': auth_token,
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': '*/*',
        'Accept-Language': 'tr-TR,tr;q=0.9,en;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-origin',
        'X-Debug-Options': 'bugReporterEnabled',
        'X-Discord-Locale': 'tr',
        'X-Super-Properties': 'eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiQ2hyb21lIiwiZGV2aWNlIjoiIiwic3lzdGVtX2xvY2FsZSI6InRyLVRSIiwiYnJvd3Nlcl91c2VyX2FnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEyMC4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiYnJvd3Nlcl92ZXJzaW9uIjoiMTIwLjAuMC4wIiwib3NfdmVyc2lvbiI6IjEwIiwicmVmZXJyZXIiOiIiLCJyZWZlcnJpbmdfZG9tYWluIjoiIiwicmVmZXJyZXJfY3VycmVudCI6IiIsInJlZmVycmluZ19kb21haW5fY3VycmVudCI6IiIsInJlbGVhc2VfY2hhbm5lbCI6InN0YWJsZSIsImNsaWVudF9idWlsZF9udW1iZXIiOjI1MTk4MCwiY2xpZW50X2V2ZW50X3NvdXJjZSI6bnVsbH0='
    }
    
    try:
        print(f"{Fore.CYAN}Sunucu listesi alınıyor...{Style.RESET_ALL}")
        response = requests.get('https://discord.com/api/v9/users/@me/guilds', headers=headers, timeout=10)
        
        print(f"{Fore.CYAN}Yanıt kodu: {response.status_code}{Style.RESET_ALL}")
        
        if response.status_code == 400:
            print(f"{Fore.RED}Hata 400: Geçersiz istek{Style.RESET_ALL}")
            try:
                error_data = response.json()
                print(f"{Fore.RED}Hata detayı: {error_data}{Style.RESET_ALL}")
            except:
                print(f"{Fore.RED}Yanıt içeriği: {response.text[:200]}{Style.RESET_ALL}")
            return None
        elif response.status_code == 401:
            print(f"{Fore.RED}Hata 401: Geçersiz token{Style.RESET_ALL}")
            return None
        elif response.status_code == 403:
            print(f"{Fore.RED}Hata 403: Erişim reddedildi{Style.RESET_ALL}")
            return None
        elif response.status_code == 429:
            print(f"{Fore.RED}Hata 429: Çok fazla istek{Style.RESET_ALL}")
            return None
            
        response.raise_for_status()
        guilds = response.json()
        # Sadece üye olduğu sunucuları döndür (owner olmadığı)
        return [guild for guild in guilds if not guild.get('owner', False)]
        
    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}Bağlantı hatası: {e}{Style.RESET_ALL}")
        return None

def leave_guild(token, guild_id):
    headers = {
        'Authorization': token,
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.delete(f'https://discord.com/api/v9/users/@me/guilds/{guild_id}', headers=headers)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}Hata: {e}{Style.RESET_ALL}")
        return False

def main():
    # Ekranı temizle
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # ASCII sanatını yazdır
    print_ascii_art()
    
    print(f"{Fore.YELLOW}Discord Sunucu Ayrılma Programı{Style.RESET_ALL}")
    print(f"{Fore.RED}UYARI: Bu program tüm sunuculardan ayrılmanızı sağlayacaktır!{Style.RESET_ALL}")
    print(f"{Fore.RED}Sahip olduğunuz sunuculardan ayrılamazsınız.{Style.RESET_ALL}")
    print(f"{Fore.RED}Lütfen dikkatli kullanın.{Style.RESET_ALL}\n")
    
    # Token al
    token = input("Discord Token'inizi girin: ").strip()
    
    # Kullanıcı bilgilerini al
    user_info = get_user_info(token)
    if not user_info:
        print(f"{Fore.RED}Geçersiz token veya bağlantı hatası!{Style.RESET_ALL}")
        return
    
    # Kullanıcı bilgilerini göster
    username = user_info.get('username', 'Bilinmiyor')
    discriminator = user_info.get('discriminator', '0000')
    user_id = user_info.get('id', 'Bilinmiyor')
    created_at = user_info.get('created_at', 'Bilinmiyor')
    
    # Discord'un epoch zamanı (2015-01-01)
    discord_epoch = 1420070400000
    created_date = 'Bilinmiyor'  # Varsayılan değer
    
    if created_at != 'Bilinmiyor':
        try:
            # Discord ID'sinden oluşturulma tarihini hesapla
            timestamp = ((int(user_id) >> 22) + discord_epoch) / 1000
            created_date = datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
        except:
            created_date = created_at
    
    print(f"\n{Fore.GREEN}Giriş başarılı!{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Kullanıcı: {username}#{discriminator}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Hesap ID: {user_id}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Hesap Oluşturulma Tarihi: {created_date}{Style.RESET_ALL}")
    
    # Sunucu listesini al
    print(f"\n{Fore.YELLOW}Sunucu listesi alınıyor...{Style.RESET_ALL}")
    guilds = get_guilds(token)
    
    if guilds is None:
        print(f"{Fore.RED}Sunucu listesi alınamadı!{Style.RESET_ALL}")
        return
    
    guild_count = len(guilds)
    print(f"{Fore.CYAN}Ayrılabilecek sunucu sayısı: {guild_count}{Style.RESET_ALL}")
    
    if guild_count == 0:
        print(f"{Fore.YELLOW}Ayrılabilecek sunucu bulunamadı.{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Not: Sahip olduğunuz sunuculardan ayrılamazsınız.{Style.RESET_ALL}")
        return
    
    # Sunucuları listele
    print(f"\n{Fore.CYAN}Ayrılacak sunucular:{Style.RESET_ALL}")
    for i, guild in enumerate(guilds, 1):
        guild_name = guild.get('name', 'Bilinmeyen Sunucu')
        member_count = guild.get('approximate_member_count', 'Bilinmiyor')
        print(f"{Fore.YELLOW}[{i}] {guild_name} (Üye: {member_count}){Style.RESET_ALL}")
    
    # Onay iste
    print(f"\n{Fore.RED}TÜM sunuculardan ayrılacaksınız!{Style.RESET_ALL}")
    confirmation = input("Devam etmek için '+' işaretini, iptal etmek için '-' işaretini girin: ").strip()
    
    if confirmation == '+':
        print(f"\n{Fore.RED}SUNUCULARDAN AYRILIYOR...{Style.RESET_ALL}")
        success_count = 0
        fail_count = 0
        
        for i, guild in enumerate(guilds, 1):
            guild_id = guild['id']
            guild_name = guild.get('name', 'Bilinmeyen Sunucu')
            
            print(f"{Fore.YELLOW}[{i}/{guild_count}] {guild_name} sunucusundan ayrılıyor...{Style.RESET_ALL}")
            
            if leave_guild(token, guild_id):
                print(f"{Fore.GREEN}✓ {guild_name} sunucusundan ayrıldı.{Style.RESET_ALL}")
                success_count += 1
            else:
                print(f"{Fore.RED}✗ {guild_name} sunucusundan ayrılamadı.{Style.RESET_ALL}")
                fail_count += 1
            
            # Rate limiting için kısa bekleme
            time.sleep(1)
        
        print(f"\n{Fore.CYAN}İşlem tamamlandı!{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Başarıyla ayrılınan: {success_count}{Style.RESET_ALL}")
        print(f"{Fore.RED}Ayrılınamayan: {fail_count}{Style.RESET_ALL}")
        
    elif confirmation == '-':
        print(f"\n{Fore.GREEN}İşlem iptal edildi.{Style.RESET_ALL}")
    else:
        print(f"\n{Fore.RED}Geçersiz seçenek. İşlem iptal edildi.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()