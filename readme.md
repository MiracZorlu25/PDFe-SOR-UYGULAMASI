# Çoklu PDF Sohbet Uygulaması


## Giriş
------------
Çoklu PDF Sohbet Uygulaması, birden fazla PDF belgesiyle sohbet etmenizi sağlayan bir Python uygulamasıdır. Doğal dil kullanarak PDF'ler hakkında sorular sorabilir ve uygulama belgelerin içeriğine dayalı olarak ilgili yanıtlar sağlar. Bu uygulama, sorgularınıza doğru yanıtlar üretmek için bir dil modeli kullanır. Lütfen uygulamanın yalnızca yüklenen PDF'lerle ilgili sorulara yanıt vereceğini unutmayın.

## Nasıl Çalışır
------------

![Çoklu PDF Sohbet Uygulaması Diyagramı](./docs/PDF-LangChain.jpg)

Uygulama, sorularınıza yanıt vermek için şu adımları takip eder:

1. PDF Yükleme: Uygulama birden fazla PDF belgesini okur ve metin içeriğini çıkarır.

2. Metin Parçalama: Çıkarılan metin, etkili bir şekilde işlenebilecek daha küçük parçalara bölünür.

3. Dil Modeli: Uygulama, metin parçalarının vektör temsillerini (gömme) oluşturmak için bir dil modeli kullanır.

4. Benzerlik Eşleştirme: Bir soru sorduğunuzda, uygulama bunu metin parçalarıyla karşılaştırır ve anlamsal olarak en benzer olanları belirler.

5. Yanıt Üretme: Seçilen parçalar dil modeline iletilir ve PDF'lerin ilgili içeriğine dayalı bir yanıt üretilir.

## Gereksinimler ve Kurulum
----------------------------
Çoklu PDF Sohbet Uygulamasını kurmak için lütfen şu adımları izleyin:

1. Depoyu yerel makinenize klonlayın.

2. Aşağıdaki komutu çalıştırarak gerekli bağımlılıkları yükleyin:
   ```
   pip install -r requirements.txt
   ```

3. OpenAI'dan bir API anahtarı edinin ve proje dizinindeki `.env` dosyasına ekleyin.
```commandline
OPENAI_API_KEY=gizli_api_anahtarınız
```

## Kullanım
-----
Çoklu PDF Sohbet Uygulamasını kullanmak için şu adımları izleyin:

1. Gerekli bağımlılıkları yüklediğinizden ve OpenAI API anahtarını `.env` dosyasına eklediğinizden emin olun.

2. Streamlit CLI kullanarak `app.py` dosyasını çalıştırın. Aşağıdaki komutu yürütün:
   ```
   streamlit run app.py
   ```

3. Uygulama varsayılan web tarayıcınızda açılacak ve kullanıcı arayüzünü görüntüleyecektir.

4. Verilen talimatları izleyerek uygulamaya birden fazla PDF belgesi yükleyin.

5. Sohbet arayüzünü kullanarak yüklenen PDF'ler hakkında doğal dilde sorular sorun.


## Lisans
-------
Çoklu PDF Sohbet Uygulaması"# PDFE-SOR-UYGULAMASI" 
"# PDFE-SOR-UYGULAMASI" 
"# PDFE-SOR-UYGULAMASI" 
"# PDFe-SOR-UYGULAMASI" 
