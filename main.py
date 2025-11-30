import streamlit as st
import google.generativeai as genai
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import ssl

# Reading Passage Content
reading_passage_title = "FAUT-IL ÊTRE MÉCHANT POUR RÉUSSIR ?"
reading_passage_text = """Non, il vaut mieux avoir du talent ! Et pour réussir à grande échelle, il faut même probablement le talent de savoir inspirer les autres, de leur donner du souffle, de l’envie, de la liberté, des idées – ce qui n’est pas loin de s’appeler « gentillesse ». Évidemment, la gentillesse est rarement entendue ainsi ; elle a souvent mauvaise presse. On la soupçonne de sensiblerie, de niaiserie – « Il est gentil, un peu trop peut-être… » –, tandis qu’on prête volontiers au méchant toutes les vertus. On l’imagine stratège, calculateur, fort. On le voit en winner d’entreprise, en animal politique à la peau dure, et dans le domaine littéraire on répète à l’envi la phrase de Gide : « On ne fait pas de bonne littérature avec des bons sentiments. » C’est dire à quel point, dans tous les champs de la réussite occidentale, la méchanceté est valorisée au détriment d’une gentillesse qui fait un peu pitié. Il existe même un proverbe normand – « Gentillesse n’a qu’un œil » – pour dire que le gentil ne comprend pas grand-chose, qu’il ne voit pas les roues tourner.
C’est oublier la valeur aristocratique de la gentillesse : tout le monde ne peut pas se permettre de réussir en se comportant bien ; de réussir en retrouvant le geste du gentilhomme et pas simplement celui du conquérant impitoyable. Pour réussir, il ne faut peut-être pas simplement chercher à passer devant les autres, mais vouloir aussi se dépasser soi-même. Vouloir écraser les autres, c’est obéir à ses pulsions. Réussir vraiment, c’est plutôt réussir à sublimer ses pulsions refoulées.
Ne confondons donc pas la méchanceté avec la sublimation de notre agressivité naturelle. L’agressivité est probablement l’un des moteurs décisifs de nos combats, de notre créativité, de notre réussite, mais ceux qui réussissent vraiment ne sont pas ceux qui se livrent à elle immédiatement. Le talent vient souvent de notre capacité à sublimer cette agressivité refoulée. Le méchant y échoue, égaré dans ses pulsions contre-productives. Il consomme son énergie à vouloir nuire, au lieu de l’employer à inventer l’avenir. Convaincu qu’il faut diviser pour régner, il conçoit le pouvoir comme une prise : il fantasme l’accroissement de sa puissance dans ce qu’il prend aux autres. Le temps, bien souvent, aura raison de lui. Il finira par rencontrer plus méchant que lui et, quand bien même cela n’arriverait jamais, il aura vécu toute sa vie dans cette crainte. À l’inverse, l’enseignant, l’artiste, le manager… peuvent réussir vraiment et accroître leur pouvoir en en offrant en même temps aux autres : avoir du pouvoir, c’est alors donner du pouvoir. Et donc savoir déléguer, déclencher, inspirer. Et même aimer déléguer, déclencher, inspirer – ce qui est difficile pour le méchant. Cette forme supérieure de gentillesse n’exclut ni l’intérêt ni la sublimation de l’agressivité primitive. Nous sommes de toute façon ambivalents : aimer le développement des autres ne signifie pas que nous soyons délivrés de toute agressivité ou envie de dominer. Il ne faut pas être méchant pour réussir, mais plutôt assumer cette ambivalence et en faire quelque chose."""

# Page configuration
st.set_page_config(page_title="Fransızca Okuma Sınavı", page_icon="🇫🇷")

# Configure Gemini API
try:
    api_key = st.secrets["general"]["GEMINI_API_KEY"]
    if api_key == "YOUR_API_KEY_HERE":
        st.error("Lütfen .streamlit/secrets.toml dosyasındaki API anahtarını güncelleyin.")
        st.stop()
    genai.configure(api_key=api_key)
except Exception as e:
    st.error(f"API anahtarı yapılandırma hatası: {e}")
    st.stop()

# Custom CSS for styling
st.markdown("""
    <style>
    .reading-box {
        background-color: #f0f2f6;
        color: #31333F;
        border-left: 5px solid #4e8cff;
        padding: 20px;
        border-radius: 5px;
        margin-bottom: 20px;
        font-size: 1.1em;
        font-family: 'Georgia', serif;
    }
    .question-box {
        margin-top: 10px;
    }
    </style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("logo_new.png", use_container_width=True)

st.markdown("<h1 style='text-align: center;'>Fransızca Okuduğunu Anlama</h1>", unsafe_allow_html=True)

# Reading Passage
st.markdown("<h2 style='text-align: center;'>Okuma Parçası</h2>", unsafe_allow_html=True)
st.markdown("""
    <div class="reading-box">
        <h3>FAUT-IL ÊTRE MÉCHANT POUR RÉUSSIR ?</h3>
        <p>Non, il vaut mieux avoir du talent ! Et pour réussir à grande échelle, il faut même probablement le talent de savoir inspirer les autres, de leur donner du souffle, de l’envie, de la liberté, des idées – ce qui n’est pas loin de s’appeler « gentillesse ». Évidemment, la gentillesse est rarement entendue ainsi ; elle a souvent mauvaise presse. On la soupçonne de sensiblerie, de niaiserie – « Il est gentil, un peu trop peut-être… » –, tandis qu’on prête volontiers au méchant toutes les vertus. On l’imagine stratège, calculateur, fort. On le voit en winner d’entreprise, en animal politique à la peau dure, et dans le domaine littéraire on répète à l’envi la phrase de Gide : « On ne fait pas de bonne littérature avec des bons sentiments. » C’est dire à quel point, dans tous les champs de la réussite occidentale, la méchanceté est valorisée au détriment d’une gentillesse qui fait un peu pitié. Il existe même un proverbe normand – « Gentillesse n’a qu’un œil » – pour dire que le gentil ne comprend pas grand-chose, qu’il ne voit pas les roues tourner. </p>
        <p>C’est oublier la valeur aristocratique de la gentillesse : tout le monde ne peut pas se permettre de réussir en se comportant bien ; de réussir en retrouvant le geste du gentilhomme et pas simplement celui du conquérant impitoyable. Pour réussir, il ne faut peut-être pas simplement chercher à passer devant les autres, mais vouloir aussi se dépasser soi-même. Vouloir écraser les autres, c’est obéir à ses pulsions. Réussir vraiment, c’est plutôt réussir à sublimer ses pulsions refoulées. </p>
        <p>Ne confondons donc pas la méchanceté avec la sublimation de notre agressivité naturelle. L’agressivité est probablement l’un des moteurs décisifs de nos combats, de notre créativité, de notre réussite, mais ceux qui réussissent vraiment ne sont pas ceux qui se livrent à elle immédiatement. Le talent vient souvent de notre capacité à sublimer cette agressivité refoulée. Le méchant y échoue, égaré dans ses pulsions contre-productives. Il consomme son énergie à vouloir nuire, au lieu de l’employer à inventer l’avenir. Convaincu qu’il faut diviser pour régner, il conçoit le pouvoir comme une prise : il fantasme l’accroissement de sa puissance dans ce qu’il prend aux autres. Le temps, bien souvent, aura raison de lui. Il finira par rencontrer plus méchant que lui et, quand bien même cela n’arriverait jamais, il aura vécu toute sa vie dans cette crainte. À l’inverse, l’enseignant, l’artiste, le manager… peuvent réussir vraiment et accroître leur pouvoir en en offrant en même temps aux autres : avoir du pouvoir, c’est alors donner du pouvoir. Et donc savoir déléguer, déclencher, inspirer. Et même aimer déléguer, déclencher, inspirer – ce qui est difficile pour le méchant. Cette forme supérieure de gentillesse n’exclut ni l’intérêt ni la sublimation de l’agressivité primitive. Nous sommes de toute façon ambivalents : aimer le développement des autres ne signifie pas que nous soyons délivrés de toute agressivité ou envie de dominer. Il ne faut pas être méchant pour réussir, mais plutôt assumer cette ambivalence et en faire quelque chose.</p>
        <p><i>Où trouver la force ? et autres questions existentielles</i>, Charles Pépin.</p>
    </div>
""", unsafe_allow_html=True)

# Questions
st.subheader("Sorular")
questions = [
    "**1.** Selon le texte, comment la société occidentale perçoit-elle la gentillesse par rapport à la méchanceté ?",
    "**2.** Quelles sont les qualités nécessaires pour « réussir à grande échelle » selon l'auteur ?",
    "**3.** Expliquez la différence que l’auteur fait entre « vouloir écraser les autres » et « se dépasser soi-même ».",
]

user_answers = []
for q in questions:
    user_answers.append(st.text_input(q, key=q))

# Check Answers Button
if st.button("Cevaplarımı Kontrol Et"):
    # Check if all fields are filled (optional, but good for UX)
    if not any(user_answers):
        st.warning("Lütfen en az bir soruya cevap verin.")
    else:
        with st.spinner("Öğretmen cevaplarınızı kontrol ediyor..."):
            try:
                model = genai.GenerativeModel('gemini-2.5-pro')
                
                prompt = f"""
                Sen bir Fransızca öğretmenisin, yalnızca Fransızca cevap ver. Aşağıdaki okuma parçasına göre öğrencinin verdiği cevapları kontrol et.
                
                Okuma Parçası:
                "{reading_passage_title}"
                "{reading_passage_text}"
                
                Sorular ve Öğrenci Cevapları:
                """
                
                for i, (q, a) in enumerate(zip(questions, user_answers)):
                    prompt += f"\nSoru: {q}\nCevap: {a if a else 'Boş bırakıldı'}\n"
                
                prompt += """
                Lütfen her soru için:
                1. Cevabın doğruluğunu (içerik olarak) kontrol et, eğer cevap doğru değilse doğru cevabı ver. 
                2. Dilbilgisi hatası varsa bunları teker teker belirt ve doğrusunu açıkla.
                3. Her sorunun cevabını ve dilbilgisi hatasını ayrı ayrı yazdır.
                
                Önemli: Cevaplarını ve genel değerlendirmeni doğrudan öğrenciye hitap ederek yap ("sen" dili kullan). Örneğin "Cevabın doğru", "Şurada hata yapmışsın" gibi. Öğrenciyle konuşuyormuş gibi samimi ve teşvik edici ol.
                
                Yanıtın nazik ve öğretici bir dille olsun.
                """
                
                response = model.generate_content(prompt)
                st.session_state.evaluation_result = response.text
                
            except Exception as e:
                st.error(f"Bir hata oluştu: {e}")

if 'evaluation_result' not in st.session_state:
    st.session_state.evaluation_result = None

if st.session_state.evaluation_result:
    st.markdown("### Değerlendirme Sonucu")
    st.markdown(st.session_state.evaluation_result)
    
    st.markdown("---")
    st.subheader("Sonuçları Gönder")
    
    with st.form("email_form"):
        col_name, col_email, col_btn = st.columns([2, 2, 1])
        with col_name:
            student_name = st.text_input("İsim:", placeholder="Adınız Soyadınız")
        with col_email:
            student_email = st.text_input("E-mail:", placeholder="E-posta adresiniz")
        with col_btn:
            # Add some vertical spacing to align button with input
            st.write("") 
            st.write("")
            submitted = st.form_submit_button("Gönder")
            
        if submitted:
            if not student_name or not student_email:
                st.error("Lütfen isim ve e-posta alanlarını doldurun.")
            else:
                try:
                    sender_email = st.secrets["email"]["SENDER_EMAIL"]
                    password = st.secrets["email"]["SENDER_PASSWORD"]
                    teacher_email = "ilkerkocael@gmail.com"
                    recipients = [teacher_email, student_email]
                    
                    message = MIMEMultipart()
                    message["From"] = sender_email
                    message["To"] = ", ".join(recipients)
                    message["Subject"] = f"Fransızca Sınav Sonucu - {student_name}"
                    
                    # Format answers for email
                    answers_text = "\n".join([f"{q}\nCevap: {a}" for q, a in zip(questions, user_answers)])
                    
                    body = f"""
Öğrenci: {student_name}

--- Okuma Parçası ---
{reading_passage_title}
{reading_passage_text}

--- Sınav Cevapları ---
{answers_text}

--- Değerlendirme ---
{st.session_state.evaluation_result}
                    """
                    message.attach(MIMEText(body, "plain"))
                    
                    context = ssl.create_default_context()
                    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                        server.login(sender_email, password)
                        server.sendmail(sender_email, recipients, message.as_string())
                    
                    st.success(f"Sonuçlar {teacher_email} ve {student_email} adreslerine gönderildi!")
                except Exception as e:
                    st.error(f"E-posta gönderilirken hata oluştu: {e}")
                    st.info("Lütfen .streamlit/secrets.toml dosyasında e-posta ayarlarının doğru olduğundan emin olun.")
