import os, time
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv(dotenv_path='../.env')
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")

def get_token():
    url = "https://id.twitch.tv/oauth2/token"
    params = {
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET,
        'grant_type': 'client_credentials'
    }
    response = requests.post(url, params=params)
    return response.json()['access_token'] if response.status_code == 200 else None

def search_years_dict(titles): 
    token = get_token()
    if not token:
        print("Falha ao obter token")
        return {}
    
    url = "https://api.igdb.com/v4/games"
    headers = {
        'Client-ID': CLIENT_ID,
        'Authorization': f'Bearer {token}'
    }
    
    year_dict = {}
    
    print(f"Buscando {len(titles)} títulos...\n")
    
    for i, title in enumerate(titles, 1):
        # Busca 3 resultados para ter fallback
        body = f'fields name, first_release_date; search "{title}"; limit 3;'
        
        try:
            response = requests.post(url, headers=headers, data=body, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if data:
                    found_year = None
                    
                    for game in data:
                        if game.get('first_release_date'):
                            try:
                                year = datetime.fromtimestamp(game['first_release_date']).year
                                
                                if 2005 <= year <= 2016:
                                    found_year = year
                                    break  # Para no primeiro resultado válido
                            except:
                                continue
                    
                    if found_year:
                        year_dict[title] = found_year
                        print(f"O {i:3d}/{len(titles)}: {title[:30]:30} {found_year}")
                    else:
                        if data[0].get('first_release_date'):
                            try:
                                bad_year = datetime.fromtimestamp(data[0]['first_release_date']).year
                                print(f"X {i:3d}/{len(titles)}: {title[:30]:30} {bad_year} (fora de 2005-2016)")
                            except:
                                print(f"X {i:3d}/{len(titles)}: {title[:30]:30} Sem ano válido")
                        else:
                            print(f"X {i:3d}/{len(titles)}: {title[:30]:30} Sem data")
                else:
                    print(f"X {i:3d}/{len(titles)}: {title[:30]:30} Não encontrado")
            else:
                print(f"X {i:3d}/{len(titles)}: {title[:30]:30} ERRO {response.status_code}")
        
        except Exception as e:
            print(f"X {i:3d}/{len(titles)}: {title[:30]:30} ERRO: {str(e)[:30]}")
        
        time.sleep(0.26)
    
    return year_dict

