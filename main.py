import sounddevice as sd
import numpy as np
import speech_recognition as sr
import scipy.io.wavfile as wav
import random
import time

# verilerim
seviyeye_gore_kelimeler = {
    "kolay": ["kedi", "köpek", "elma"],
    "orta": ["okul", "arkadaş", "sarı"],
    "zor": ["teknoloji", "üniversite", "bilgi"]
}

cevaplar = {
    "kedi": "cat", "köpek": "dog", "elma": "apple",
    "okul": "school", "arkadaş": "friend", "sarı": "yellow",
    "teknoloji": "technology", "üniversite": "university", "bilgi": "information"
}

#zorluklar
print("--- DOĞRU KONUŞ OYUNU ---")
seviye = input("Zorluk seçin (kolay/orta/zor): ")

kelimeler = seviyeye_gore_kelimeler[seviye]
puan = 0
can = 3

#oyun kısmı
for kelime in kelimeler:
    if can <= 0:
        break

    print(f"\nCan: {can} | Puan: {puan}")
    print(f"Soru: '{kelime}' kelimesinin İngilizcesini söyleyin.")
    time.sleep(1) #time kullandım (hatırlıyorum💪💪)

    #kayıt
    duration = 3
    sample_rate = 44100
    print("Kayıt başlıyor...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
    sd.wait()
    wav.write('kayit.wav', sample_rate, recording)

    #recognizwer kullanarak kelimeleri tanıma
    recognizer = sr.Recognizer()
    with sr.AudioFile('kayit.wav') as source:
        audio = recognizer.record(source)
    
    try:
        tahmin = recognizer.recognize_google(audio, language='en-US')
        print("Söylediğiniz: ", tahmin)

        if tahmin.lower() == cevaplar[kelime]:
            print("✅ Doğru!")
            puan = puan + 10
        else:
            print("❌ Yanlış!")
            can = can - 1
    except:
        print("❓ Ses anlaşılamadı!")
        can = can - 1

# son ekran
print("\n--- OYUN BİTTİ ---")
print(f"Toplam Puan: {puan}")
