// download-product-images-v2.mjs
// Doğru URL'lerle tüm ürün görsellerini indirir
import { createWriteStream } from 'fs';
import { mkdir } from 'fs/promises';
import { get } from 'https';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const outDir = join(__dirname, 'public', 'assets', 'products');
await mkdir(outDir, { recursive: true });

function download(url, dest) {
  return new Promise((resolve) => {
    const file = createWriteStream(dest);
    const req = get(url, (res) => {
      if (res.statusCode === 301 || res.statusCode === 302) {
        file.destroy();
        return download(res.headers.location, dest).then(resolve);
      }
      if (res.statusCode !== 200) {
        file.destroy();
        process.stdout.write(` ✗ (${res.statusCode})\n`);
        return resolve(false);
      }
      res.pipe(file);
      file.on('finish', () => { file.close(); process.stdout.write(' ✓\n'); resolve(true); });
    });
    req.on('error', (err) => {
      file.destroy();
      process.stdout.write(` ✗ (${err.message})\n`);
      resolve(false);
    });
  });
}

// DOĞRU URL'LER — HTML'den direkt kopyalandı
const images = {
  // === Termokupl thumb'lar (list sayfasında background-image olarak kullanılıyor) ===
  'termokupl-bayonet-thumb.png': 'https://tekon.com.tr/images/u3118-r.png',
  'termokupl-portatif-thumb.png': 'https://tekon.com.tr/images/u3134-r.png',
  'termokupl-rekorlu-thumb.png': 'https://tekon.com.tr/images/u3170-r.png',
  'termokupl-kafali-thumb.png': 'https://tekon.com.tr/images/u3175-r.png',

  // === Termokupl detay sayfası büyük görseller ===
  // HTML'deki gerçek src değerleri:
  // bayonet: images/bayonet%20termokupllar%20sayfas%c4%b1.jpg  -> ✓ inmiş
  // portatif: images/portatif%20termokupllar%20sayfas%c4%b1.jpg -> ✓ inmiş
  // rekorlu: images/rekorlu%20ve%20di%c4%9fer%20termokupllar%20sayfas%c4%b1.jpg
  'rekorlu-termokupllar.jpg': 'https://tekon.com.tr/images/rekorlu%20ve%20di%c4%9fer%20termokupllar%20sayfas%c4%b1.jpg',
  // kafali: images/kafal%c4%b1%20termokupllar%20sayfas%c4%b1.jpg
  'kafali-termokupllar.jpg': 'https://tekon.com.tr/images/kafal%c4%b1%20termokupllar%20sayfas%c4%b1.jpg',

  // === Rezistans thumb'lar ===
  // Bu PNG'ler 404 verdi, farklı adlar deneyelim
  'rezistans-bayonet-thumb.png':  'https://tekon.com.tr/images/u3349-r.png',
  'rezistans-portatif-thumb.png': 'https://tekon.com.tr/images/u3366-r.png',
  'rezistans-rekorlu-thumb.png':  'https://tekon.com.tr/images/u3383-r.png',
  'rezistans-kafali-thumb.png':   'https://tekon.com.tr/images/u3400-r.png',

  // === Rezistans detay büyük görseller ===
  // Sayfalardan gerçek src'leri bulmamız gerekiyor
  // bayonet rezistans: images/bayonet%20rezistans%20termometreler%20sayfas%c4%b1.jpg -> ✓ inmiş
  // portatif rezistans: -> ✓ inmiş  
  // rekorlu rezistans: -> ✓ inmiş
  // kafali rezistans: images/kafal%c4%b1%20rezistans%20termometreler%20sayfas%c4%b1.jpg
  'kafali-rezistans-termometre.jpg': 'https://tekon.com.tr/images/kafal%c4%b1%20rezistans%20termometreler%20sayfas%c4%b1.jpg',

  // === Kompanzasyon kabloları ===
  // images/termokupl%20kompanzasyon%20kablolar%c4%b1.jpg
  'kompanzasyon-kablo.jpg': 'https://tekon.com.tr/images/termokupl%20kompanzasyon%20kablolar%c4%b1.jpg',

  // === Sıcaklık Transmitterleri ===
  'tt05-thumb.jpg': 'https://tekon.com.tr/images/tt05ws03.jpg',
  // tt06: 404 verdi, farklı ad dene
  'tt06-thumb.jpg': 'https://tekon.com.tr/images/tt06ws03.jpg',
  // images/tt05%20s%c4%b1cakl%c4%b1k%20transmitterleri.jpg -> ✓?  
  // Deneyeceğiz gerçek adı
  'tt05-detail.jpg': 'https://tekon.com.tr/images/tt05s%c4%b1cakl%c4%b1ktransmitteri.jpg',
  'tt06-detail.jpg': 'https://tekon.com.tr/images/tt06s%c4%b1cakl%c4%b1ktransmitteri.jpg',

  // === Seviye ===
  // images/seviye%20transmitterleri%20sayfas%c4%b1.jpg -> 404
  // dene: seviye-transmitterleri.jpg
  'seviye-transmitter.jpg': 'https://tekon.com.tr/images/seviye-transmitterleri.jpg',
  'seviye-transmitter2.jpg': 'https://tekon.com.tr/images/seviyetransmitterleri.jpg',

  // === Bağıl nem ===
  'nem-sicaklik-transmitter.jpg': 'https://tekon.com.tr/images/ba%c4%9f%c4%b1l%20nem%20ve%20s%c4%b1cakl%c4%b1k%20transmitterleri.jpg',
  'nem-sicaklik-kontrol.jpg':     'https://tekon.com.tr/images/ba%c4%9f%c4%b1l%20nem%20ve%20s%c4%b1cakl%c4%b1k%20kontrol%20cihazlar%c4%b1.jpg',

  // === Universal sinyal ===
  'universal-sinyal.jpg': 'https://tekon.com.tr/images/%c3%bcniversal%20sinyal%20transmitterleri.jpg',

  // === Sıcaklık kontrol ===
  'standart-sicaklik-kontrol.jpg':   'https://tekon.com.tr/images/standart%20s%c4%b1cakl%c4%b1k%20kontrol%20cihazlar%c4%b1.jpg',
  'zamanlamali-sicaklik-kontrol.jpg': 'https://tekon.com.tr/images/zamanlamal%c4%b1%20s%c4%b1cakl%c4%b1k%20kontrol%20cihazlar%c4%b1.jpg',

  // === Gelişmiş kontrol ===
  'gelismis-proses-kontrol.jpg': 'https://tekon.com.tr/images/geli%c5%9fmi%c5%9f%20proses%20kontrol%20cihazlar%c4%b1.jpg',
  'gelismis-adim-kontrol.jpg':   'https://tekon.com.tr/images/geli%c5%9fmi%c5%9f%20ad%c4%b1m%20kontrol%20cihazlar%c4%b1.jpg',

  // === Seri iletişim ===
  'seri-iletisim-adaptor.jpg': 'https://tekon.com.tr/images/seri%20ileti%c5%9fim%20adapt%c3%b6rleri.jpg',
};

console.log(`\nToplam ${Object.keys(images).length} görsel denenecek...\n`);
let ok = 0, fail = 0;
for (const [name, url] of Object.entries(images)) {
  process.stdout.write(`  ⬇  ${name} ...`);
  const success = await download(url, join(outDir, name));
  if (success) ok++; else fail++;
}
console.log(`\n✓ Başarılı: ${ok}   ✗ Başarısız: ${fail}`);
