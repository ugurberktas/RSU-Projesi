#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Collatz Sanısı Tabanlı Rastgele Sayı Üreteci (CollatzRNG)

Bu modül, Collatz Sanısı'nın adımlarını kullanarak rastgele bitler ve 
tam sayılar üreten bir sınıf içerir.
"""

import time
from typing import Optional


class CollatzRNG:
    """
    Collatz Sanısı'na dayalı Rastgele Sayı Üreteci sınıfı.
    
    Collatz algoritmasının adımlarını kullanarak rastgele bitler üretir
    ve bu bitleri birleştirerek tam sayılar oluşturur.
    """
    
    def __init__(self, seed: Optional[int] = None):
        """
        CollatzRNG sınıfını başlatır.
        
        Args:
            seed (Optional[int]): Başlangıç değeri. Belirtilmezse 
                                 o anki sistem zamanı kullanılır.
        """
        # Seed belirtilmemişse timestamp kullan
        if seed is None:
            self.seed = int(time.time())
        else:
            self.seed = seed
            
        # Mevcut Collatz değeri
        self.current_value = self.seed
        print(f"CollatzRNG başlatıldı. Seed: {self.seed}")
    
    def _collatz_step(self, n: int) -> int:
        """
        Collatz algoritmasının bir adımını uygular.
        
        Args:
            n (int): Mevcut sayı
            
        Returns:
            int: Bir sonraki Collatz değeri
        """
        if n % 2 == 0:
            # Çift sayı ise 2'ye böl
            return n // 2
        else:
            # Tek sayı ise 3n + 1 yap
            return 3 * n + 1
    
    def _generate_bit(self) -> int:
        """
        Collatz adımlarını kullanarak tek bir rastgele bit üretir.
        
        Returns:
            int: 0 veya 1
        """
        # Collatz adımını uygula
        self.current_value = self._collatz_step(self.current_value)
        
        # Sayının son bitini rastgele bit olarak kullan
        # Bu, çift/tek durumuna göre 0 veya 1 verir
        return self.current_value % 2
    
    def generate_random_bits(self, bit_count: int) -> str:
        """
        Belirtilen sayıda rastgele bit üretir.
        
        Args:
            bit_count (int): Üretilecek bit sayısı
            
        Returns:
            str: Üretilen bitlerin dizisi (örn: "10110101")
        """
        if bit_count <= 0:
            raise ValueError("Bit sayısı pozitif olmalıdır")
        
        bits = []
        for _ in range(bit_count):
            bit = self._generate_bit()
            bits.append(str(bit))
        
        return ''.join(bits)
    
    def generate_random_int(self, bit_length: int = 32) -> int:
        """
        Belirtilen bit uzunluğunda rastgele tam sayı üretir.
        
        Args:
            bit_length (int): Üretilecek tam sayının bit uzunluğu (varsayılan: 32)
            
        Returns:
            int: Üretilen rastgele tam sayı
        """
        if bit_length <= 0 or bit_length > 64:
            raise ValueError("Bit uzunluğu 1-64 aralığında olmalıdır")
        
        # Belirtilen uzunlukta bitler üret
        bits = self.generate_random_bits(bit_length)
        
        # Bit dizisini tam sayıya çevir
        return int(bits, 2)
    
    def reset(self, new_seed: Optional[int] = None):
        """
        Üreteci sıfırlar ve yeni bir seed atar.
        
        Args:
            new_seed (Optional[int]): Yeni seed değeri. Belirtilmezse 
                                    o anki sistem zamanı kullanılır.
        """
        self.__init__(new_seed)


def main():
    """
    CollatzRNG sınıfını test eden ana fonksiyon.
    """
    print("=== Collatz Sanısı Tabanlı Rastgele Sayı Üreteci Testi ===\n")
    
    # Farklı seed değerleri ile üreteçler oluştur
    rng1 = CollatzRNG(seed=42)
    rng2 = CollatzRNG()  # Otomatik seed ile
    
    print("1. Üreteç (seed=42) ile 10 tane 32-bit rastgele sayı:")
    for i in range(10):
        random_num = rng1.generate_random_int(32)
        print(f"   Sayı {i+1}: {random_num}")
    
    print(f"\n2. Üreteç (otomatik seed={rng2.seed}) ile 10 tane 16-bit rastgele sayı:")
    for i in range(10):
        random_num = rng2.generate_random_int(16)
        print(f"   Sayı {i+1}: {random_num}")
    
    # Bit üretim testi
    print(f"\n3. Bit üretim testi (20 bit):")
    bits = rng1.generate_random_bits(20)
    print(f"   Üretilen bitler: {bits}")
    print(f"   Tam sayı karşılığı: {int(bits, 2)}")
    
    # Farklı bit uzunlukları testi
    print(f"\n4. Farklı bit uzunlukları testi:")
    for bits in [8, 16, 32, 64]:
        num = rng2.generate_random_int(bits)
        max_val = (1 << bits) - 1
        print(f"   {bits}-bit: {num} (maksimum: {max_val})")
    
    print(f"\n=== Test Tamamlandı ===")


if __name__ == "__main__":
    main()
