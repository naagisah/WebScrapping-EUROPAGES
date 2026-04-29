from selenium.webdriver.common.actions.interaction import Pause
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import time

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option(
    'prefs', {'profile.managed_default_content_settings.media_stream': 2}
)
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
#options.add_argument('--disable-extensions')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument(
    '--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies'
)
options.add_argument('--autoplay-policy=user-required')
ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://www.europages.fr/')

monbouton = WebDriverWait(monpilote, timeout=3).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="cookiescript_accept"]')))
monbouton.click()


listZoneCaracteristiques = WebDriverWait(monpilote, timeout=3).until(expected_conditions.presence_of_all_elements_located((By.XPATH, '//*[@id="__nuxt"]/div/div[1]/div[3]/div[2]/div[1]/section/div[2]/div[1]/div[*]/div[2]/div[2]')))

print('Caracteristiques', len(listZoneCaracteristiques))

listZoneChiffres = WebDriverWait(monpilote, timeout=3).until(expected_conditions.presence_of_all_elements_located
((By.XPATH, '//*[@id="__nuxt"]/div/div[1]/div[3]/div[2]/div[1]/section/div[2]/div[1]/div[*]/div[2]/div[1]/div/div/div/span')))

print('Chiffres', len(listZoneChiffres))


a = []

a.append (['caracteristiques'])
for x in listZoneCaracteristiques :
    caracteristiques = x.text
    print(caracteristiques)
    if caracteristiques !="":
        g = [ caracteristiques ]
        a.append( g )

b = []
b.append(['Chiffres'])
for x in listZoneChiffres :
    Chiffres = x.text
    print(Chiffres)
    if Chiffres !="":
        g = [ Chiffres ]
        b.append( g )

resultat = []

for i in range( len(a)):
    caracteristiques = a[i][0]
    Chiffres = b[i][0]
    resultat.append( [caracteristiques, Chiffres] )

import csv
fichier = open( "listecaracteristiqueschiffreseuropages.csv" , "w" )
écrivain = csv.writer( fichier , delimiter="," )
écrivain.writerows(resultat)
fichier.close()

input("Pause")