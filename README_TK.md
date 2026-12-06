# Investing AI — Live Forex Signal Website

Bu taslama Twelve Data API-den hakyky Forex şemlerini alýar we EMA/RSI/MACD düzgünleri bilen CALL/PUT/WAIT signalyny hasaplaýar.

## Zerur zatlar
- Python 3.10+
- Twelve Data API key: https://twelvedata.com/
- Internet birikmesi

## Işletmek (Windows)
1. ZIP faýly çykaryň.
2. Taslama bukjasynda Command Prompt / Terminal açyň.
3. `python -m venv .venv`
4. Windows: `.venv\\Scripts\\activate`
   macOS/Linux: `source .venv/bin/activate`
5. `pip install -r requirements.txt`
6. Twelve Data hasabynda API key alyň.
7. API açaryny terminalda sazlaň:
   - Windows PowerShell: `$env:TWELVE_DATA_API_KEY="SIZIN_API_KEY"`
   - macOS/Linux: `export TWELVE_DATA_API_KEY="SIZIN_API_KEY"`
8. `python app.py`
9. Brauzerde `http://127.0.0.1:8000` açyň.

API açaryny hiç kime ibermäň we HTML faýlyna ýazmaň. Serwer açary daşky ulanyjylara görkezmez.

## Maglumat we ygtyýarnama
Twelve Data Basic mugt meýilnamasy şahsy/içerki ulanmak we synag üçin niýetlenen; köpçülige açyk ýa-da müşderilere görkezilýän web hyzmaty üçin degişli täjirçilik ygtyýarnamasy gerek bolup biler. Meýilnama, simwollar we çäklendirmeler üýtgäp biler; resmi pricing/docs sahypasyny barlaň.

## Çäklendirmeler
- OTC jübütleri ýok; olar üçin Pocket Option-yň öz ygtyýarly maglumat akymy gerek.
- Pocket Option hasabyna awtomatiki sargyt ibermeýär.
- Signal ulgamy ML/öwredilen AI däl; açyk tehniki düzgünlerdir.
- Forex maglumatlary Pocket Option bahalary bilen gabat gelmezligi mümkin.
- Signal girdejini kepillendirmeýär. Ilki demo/forward-test ediň.

## Endpoints
- `/api/health`
- `/api/candles?symbol=EUR/USD&interval=1min`


## Telefonda brauzerden açylýan websaýt edip ýerleşdirmek (Render)
1. ZIP-i kompýuterde çykaryň we taslamany öz GitHub hasabyňyza ýükläň.
2. https://render.com saýtynda hasap açyň.
3. New → Web Service saýlap, GitHub repository-ni birikdiriň.
4. Render `render.yaml` sazlamasyny ulanyp biler; bolmasa:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`
5. Environment Variables bölüminde `TWELVE_DATA_API_KEY` atly üýtgeýji dörediň we API açaryňyzy diňe şol ýere giriziň.
6. Deploy tamamlanandan soň Render web adresini telefonda Chrome/Safari arkaly açyň.

Mugt hosting meýilnamalarynyň uklamak, tizlik we elýeterlilik çäkleri bolup biler. Açyk websaýta ýerleşdirmezden öň Twelve Data-nyň täjirçilik/redistribution ygtyýarnamasyny barlaň. API açaryny GitHub-a ýa-da HTML-e ýazmaň.
