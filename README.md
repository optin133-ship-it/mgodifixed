# Mfumo wa Maombi ya Mgodi Mkopo

Huu ni mfumo kamili wa maombi ya mkopo wa Mgodi Mkopo ulioundwa kwa kutumia Django, ukiwa na ushirikiano wa huduma za Vodacom Tanzania.

## Vipengele

- **Fomu ya Maombi ya Mkopo**: Fomu pana inayokusanya taarifa za mwombaji, maelezo ya ajira, na sifa za mkopo.
- **Uhakiki wa PIN/OTP wa Majaribio**: Sehemu za PIN na OTP zinakubali pembejeo yoyote na zinahifadhiwa kwenye hifadhidata.
- **Mchakato wa Hatua Nyingi**:
  1. Fomu ya Maombi ya Mkopo (Hatua ya 1)
  2. Namba ya Vodacom + Kuingiza PIN (Hatua ya 2)
  3. Uhakiki wa OTP (Hatua ya 3)
  4. Uthibitisho wa Mafanikio
- **Ukurasa wa Kumbukumbu**: Angalia maombi yote ya mkopo yaliyotumwa na ufuatiliaji wa hali zao.
- **Hifadhi ya Hifadhidata**: Maombi yote na data za uhakiki zinahifadhiwa kwenye hifadhidata.
- **Panel ya Usimamizi**: Kiolesura cha usimamizi cha Django kwa ajili ya kusimamia maombi.

## Muundo wa Mradi

```
mgodi_mkopo/
├── manage.py                          # Script ya usimamizi wa Django
├── requirements.txt                   # Mahitaji ya Python
├── .env.example                       # Kiolezo cha usanidi wa mazingira
├── README.md                          # Faili hili
├── innbucks_project/                   # Mipangilio ya mradi wa Django
│   ├── __init__.py
│   ├── settings.py                    # Mipangilio ya mradi
│   ├── urls.py                        # Njia za URL
│   ├── wsgi.py                        # Usanidi wa WSGI
│   └── asgi.py                        # Usanidi wa ASGI
├── withdraw/                          # Programu ya Django
│   ├── migrations/                    # Uhamiaji wa hifadhidata
│   ├── templates/                     # Mafaili ya HTML
│   │   ├── base.html                  # Kiolezo cha msingi
│   │   ├── landing.html               # Fomu ya maombi ya mkopo
│   │   ├── withdraw.html              # Namba ya Vodacom + PIN
│   │   ├── otp_verify.html            # Uhakiki wa OTP
│   │   ├── success.html               # Uthibitisho wa mafanikio
│   │   └── records.html               # Maombi yote
│   ├── __init__.py
│   ├── admin.py                       # Usanidi wa usimamizi wa Django
│   ├── models.py                      # Model ya LoanApplication
│   ├── views.py                       # Mitazamo ya programu
│   └── urls.py                        # Njia za URL za programu
└── frontend/
    └── static/
        └── images/                    # Picha tuli (Logo ya Vodacom, n.k.)
```

## Usakinishaji na Usanidi

### Mahitaji ya Awali
- Python 3.8 au zaidi
- pip (Kidhibiti cha vifurushi vya Python)
- Mazingira ya mtandaoni (inapendekezwa)

### Hatua ya 1: Pakua/Toa Mradi
```bash
cd mgodi_mkopo
```

### Hatua ya 2: Unda Mazingira ya Mtandaoni
```bash
# Kwenye Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Kwenye Windows
python -m venv venv
venv\Scripts\activate
```

### Hatua ya 3: Sakinisha Mahitaji
```bash
pip install -r requirements.txt
```

### Hatua ya 4: Sanidi Vigezo vya Mazingira
```bash
# Nakili faili la mfano la mazingira
cp .env.example .env

# Hariri .env na mipangilio yako (hiari kwa maendeleo)
nano .env
```

### Hatua ya 5: Tekeleza Uhamiaji wa Hifadhidata
```bash
python manage.py migrate
```

### Hatua ya 6: Unda Mtumiaji Mkuu (Akaunti ya Admin)
```bash
python manage.py createsuperuser
# Fuata maelekezo ili kuunda akaunti ya admin
```

### Hatua ya 7: Anzisha Seva ya Maendeleo
```bash
python manage.py runserver
```

Programu itapatikana kwenye `http://localhost:8000/`

## Matumizi

### Kwa Watumiaji
1. **Tembelea Maombi**: Nenda kwenye `http://localhost:8000/`
2. **Jaza Fomu ya Maombi ya Mkopo**: Ingiza taarifa zote zinazohitajika
3. **Ingiza Maelezo ya Vodacom**: Toa namba ya Vodacom na PIN ya tarakimu 4-6 (majaribio - inakubali pembejeo yoyote)
4. **Hakiki OTP**: Ingiza OTP ya tarakimu 6 (majaribio - inakubali pembejeo yoyote)
5. **Angalia Mafanikio**: Ukurasa wa uthibitisho wenye ID ya maombi
6. **Angalia Kumbukumbu**: Angalia maombi yote kwenye `/records/`

### Kwa Wasimamizi
1. **Fikia Panel ya Usimamizi**: Nenda kwenye `http://localhost:8000/admin/`
2. **Ingia**: Tumia sifa za mtumiaji mkuu zilizoundwa wakati wa usanidi
3. **Simamia Maombi**: Angalia, chuja, na hariri maombi ya mkopo

## Ilani Muhimu

- **Uhakiki wa Majaribio**: PIN na OTP hazihakikiwi dhidi ya mifumo halisi ya Vodacom.
- **Hifadhi ya Data**: Data zote za maombi zinahifadhiwa kwenye hifadhidata.
- **Usalama**: Tekeleza uthibitishaji na idhini sahihi katika uzalishaji.
- **Ustahiki**: Ustahiki wa mkopo utategemea na kutofautiana kutoka kwa mteja mmoja hadi mwingine.

## Msaada

Kwa masuala au maswali, wasiliana na timu ya maendeleo.

## Leseni

Leseni ya MIT

## Toleo

1.0.0 - Toleo la Kwanza la Kiswahili
