import streamlit as st  # Web arayüzü oluşturmak için
from dotenv import load_dotenv  # Çevre değişkenlerini yüklemek için
from PyPDF2 import PdfReader  # PDF dosyalarını okumak için
from langchain.text_splitter import CharacterTextSplitter  # Metni parçalara bölmek için
from langchain.embeddings import OpenAIEmbeddings, HuggingFaceInstructEmbeddings  # Metin gömme işlemleri için
from langchain.vectorstores import FAISS  # Vektör depolama ve arama için
from langchain.chat_models import ChatOpenAI  # OpenAI chat fonksiyonları için
from langchain.memory import ConversationBufferMemory  # Sohbet geçmişini tutmak için
from langchain.chains import ConversationalRetrievalChain  # Sohbet zinciri oluşturmak için
from htmlTemplates import css, bot_template, user_template  # Arayüz şablonları için
from langchain.llms import HuggingFaceHub  # HuggingFace modellerini kullanmak için

def get_pdf_text(pdf_docs):
    """PDF dosyalarından metin çıkarma fonksiyonu"""
    text = ""
    for pdf in pdf_docs:  # Her PDF dosyası için döngü
        pdf_reader = PdfReader(pdf)  # PDF okuyucu nesnesi oluştur
        for page in pdf_reader.pages:  # Her sayfa için döngü
            text += page.extract_text()  # Metni çıkar ve birleştir
    return text


def get_text_chunks(text):
    """Metni küçük parçalara bölen fonksiyon"""
    text_splitter = CharacterTextSplitter(
        separator="\n",  # Yeni satırlardan böl
        chunk_size=1000,  # Her parça 1000 karakter olsun
        chunk_overlap=200,  # Parçalar arası 200 karakter örtüşme
        length_function=len  # Uzunluk ölçme fonksiyonu
    )
    chunks = text_splitter.split_text(text)  # Metni parçalara böl
    return chunks


def get_vectorstore(text_chunks):
    """Metin parçalarından vektör deposu oluşturma"""
    embeddings = OpenAIEmbeddings()  # OpenAI gömme modelini başlat
    # Alternatif: HuggingFace gömme modeli
    # embeddings = HuggingFaceInstructEmbeddings(model_name="hkunlp/instructor-xl")
    vectorstore = FAISS.from_texts(texts=text_chunks, embedding=embeddings)  # Vektör deposu oluştur
    return vectorstore


def get_conversation_chain(vectorstore):
    """Soru-cevap için sohbet zinciri kurulumu"""
    llm = ChatOpenAI()  # OpenAI sohbet modelini başlat
    # Alternatif: HuggingFace modeli
    # llm = HuggingFaceHub(repo_id="google/flan-t5-xxl", model_kwargs={"temperature":0.5, "max_length":512})

    memory = ConversationBufferMemory(
        memory_key='chat_history',  # Sohbet geçmişi için anahtar
        return_messages=True  # Mesajları sohbet formatında döndür
    )
    conversation_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,  # Kullanılacak dil modeli
        retriever=vectorstore.as_retriever(),  # Vektör deposunu sorgulayıcıya çevir
        memory=memory  # Sohbet geçmişini ekle
    )
    return conversation_chain


def handle_userinput(user_question):
    """Kullanıcı girdisini işleme ve sohbet geçmişini görüntüleme"""
    response = st.session_state.conversation({'question': user_question})  # Modelden yanıt al
    st.session_state.chat_history = response['chat_history']  # Sohbet geçmişini güncelle

    # Sohbet mesajlarını kullanıcı ve bot şablonlarıyla görüntüle
    for i, message in enumerate(st.session_state.chat_history):
        if i % 2 == 0:  # Kullanıcı mesajları
            st.write(user_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
        else:  # Bot mesajları
            st.write(bot_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)


def main():
    """Ana uygulama fonksiyonu"""
    load_dotenv()  # Çevre değişkenlerini yükle
    
    # Streamlit sayfa yapılandırması
    st.set_page_config(page_title="PDF'lerle Sohbet Et",
                       page_icon=":books:")
    st.write(css, unsafe_allow_html=True)  # Özel CSS uygula

    # Oturum durumu değişkenlerini başlat
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = None

    # Ana sayfa başlığı ve girdi alanı
    st.header("PDF'lerle Sohbet Et :books:")
    user_question = st.text_input("Belgeleriniz hakkında bir soru sorun:")
    if user_question:
        handle_userinput(user_question)

    # Belge yükleme için kenar çubuğu
    with st.sidebar:
        st.subheader("Belgeleriniz")
        pdf_docs = st.file_uploader(
            "PDF'lerinizi yükleyin ve 'İşle' butonuna tıklayın", 
            accept_multiple_files=True  # Çoklu PDF yüklemeye izin ver
        )
        if st.button("İşle"):  # İşle butonuna tıklandığında
            with st.spinner("İşleniyor..."):  # Yükleme göstergesi
                raw_text = get_pdf_text(pdf_docs)  # PDF'lerden metin çıkar
                text_chunks = get_text_chunks(raw_text)  # Metni parçalara böl
                vectorstore = get_vectorstore(text_chunks)  # Vektör deposu oluştur
                # Sohbet zincirini başlat ve oturum durumuna kaydet
                st.session_state.conversation = get_conversation_chain(vectorstore)

# Script çalıştırıldığında ana fonksiyonu başlat
if __name__ == '__main__':
    main()



