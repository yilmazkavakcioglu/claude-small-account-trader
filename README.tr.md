<div align="center">

# 📈 Small Account Trader — Day Trade ve Scalping için Claude Skill'i

**Claude için dürüst trade yeteneği.** Küçük kasayı vaatle değil matematikle büyütmek için: pozisyon büyüklüğü, iflas riski simülasyonu, işlem öncesi kontrol, trade günlüğü analizi, backtest protokolü ve güvenli Claude + aracı kurum (MCP) iş akışları.

[English](README.md) · **Türkçe**

</div>

---

> Brezilya'da 300 günden uzun day trade yapanların %97'si para kaybetti. Kamuya açık bir yarışmada 6 öncü yapay zekâ modelinin 4'ü kriptoda zarar etti; zararın büyük kısmı aşırı işlem ve komisyondan geldi.
> **Bu skill bu gerçeklerin üzerine kuruldu.** Claude'u, küçük bir hesabı gerçek bir avantaj bulana kadar ayakta tutan risk yöneticisine, koça ve kantitatif asistana dönüştürür.

## Neden bu skill

- Her strateji kanıt, maliyet ve "sistemi kapat" kuralıyla gelir.
- Lot, düşüş ve istatistikler **çalışan Python kodundan** gelir; tahmin yok.
- **Önce demo hesap.** Claude önerir, her canlı emri sen onaylarsın.
- Scalping cevaplarında maliyet sonrası başa baş kazanma oranı hesaplanır.
- ABD hisse/ETF, mikro vadeli, kripto perp, forex ve **Türkiye (BIST, VİOP, SPK kuralları)**.
- Kullanıcının dilinde cevap verir.

## Örnek sorular

```text
20.000 TL'm var. İşten sonra günde 1 saat uygulayabileceğim bir day trade sistemi kur.
Stopum 6 puan, 3.000$ hesabın %1'ini riske ediyorum. Kaç MES kontratı almalıyım?
İşlem başına %10 risk alırsam 500$'ı ne kadar hızlı büyütürüm?
Bu işlemi kontrol et: THYAO long, giriş 312, stop 308, hedef 320, ORB kurulumu.
Trade günlüğümü yüklüyorum. Nerede para kaybediyorum?
QQQ'da 5 dakikalık açılış aralığı kırılımını gerçek maliyetlerle test et.
100 bin dolarlık prop firm challenge'ı ücretine değer mi?
Claude'u Alpaca demo hesabına güvenli şekilde bağla.
```

## Kurulum

**Claude Code**

```bash
/plugin marketplace add yilmazkavakcioglu/claude-small-account-trader
/plugin install small-account-trader@yilmaz-skills
```

**Agent Skills destekleyen araçlar**

```bash
npx skills add yilmazkavakcioglu/claude-small-account-trader
```

**Manuel**

```bash
git clone https://github.com/yilmazkavakcioglu/claude-small-account-trader.git
cp -r claude-small-account-trader/skills/small-account-trader ~/.claude/skills/
```

**Claude uygulaması:** `skills/small-account-trader` klasörünü tek başına ZIP yapıp Claude'un Skills ayarlarından yükle.

## İlkeler

1. Rakamlar koddan gelir.
2. Lot stoptan hesaplanır. Sistem kanıtlanana kadar işlem başına risk %0,5–1.
3. Scalping'i maliyet belirler.
4. Maliyetli ve örneklem dışı backtest → demo → küçük canlı.
5. Claude açık onayın olmadan canlı emir vermez.

## Uyarı

Eğitim amaçlıdır, yatırım tavsiyesi değildir. Kaldıraçlı işlemler yatırdığından fazlasını kaybettirebilir. Türkiye'de kaldıraçlı işlemler yalnızca SPK yetkili kuruluşlar üzerinden yapılabilir.

---

<div align="center">

**[Yılmaz Kavakçıoğlu](https://github.com/yilmazkavakcioglu)** tarafından geliştirildi · İşine yaradıysa ⭐ **yıldız ver**, başka trader'lar da bulsun.

</div>
