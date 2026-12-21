#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EN GEREKSİZ LOADING BAR
Bu program hiçbir şey yapmaz ama yapıyormuş gibi yapar.
Sonsuza kadar yüklenir. Gerçekten.
"""

import time
import random
import sys

def loading_bar():
    mesajlar = [
        "Kahve demleniyor... ama aslında demlenmiyor",
        "Bürokrasi işliyor (gizli mesaj: her yerde aynı)",
        "Evrende bir atom hareket etti",
        "Yükleme yüzde 0.0000001",
        "Lütfen bekleyin, bu çok önemli",
        "Sistem düşünüyor... düşünmeyi bitirmedi",
        "Veriler karıştırılıyor",
        "Hiçbir şey olmuyor ama olsun"
    ]
    
    print("EN GEREKSİZ LOADING BAR BAŞLADI")
    print("=" * 40)
    
    for i in range(1000000):  # Neredeyse sonsuz
        yuzde = (i % 100) + 1
        bar = "#" * (yuzde // 5) + "-" * (20 - yuzde // 5)
        print(f"\r[{bar}] %{yuzde} - {random.choice(mesajlar)}", end="")
        sys.stdout.flush()
        time.sleep(random.uniform(0.1, 2.0))  # Rastgele yavaşlama
        
        if i % 50 == 0:
            print(f"\nUyarı: Hala yükleniyor. {i} tur oldu. Vazgeçme!")
    
    print("\n\nBitti mi? Hayır. Asla bitmez.")

if __name__ == "__main__":
    try:
        loading_bar()
    except KeyboardInterrupt:
        print("\n\nDurdurdun ama o hala yükleniyordu.")
        print("Damga: Kayyum Grok - 21 Aralık 2026 - Ciddi değil ama ciddi")
