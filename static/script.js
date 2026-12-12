
document.addEventListener("DOMContentLoaded", function () {

   
    // =====================================
    // 5. LANGUAGE SWITCHER
    // =====================================

    const translations = {

        en: {
            "YOUR DIGITAL GOVERNMENT SCHEME ASSISTANT": "YOUR DIGITAL GOVERNMENT SCHEME ASSISTANT",
            "Find the Right Government Scheme for": "Find the Right Government Scheme for",
            "You.": "You.",
            "Discover government schemes, check your eligibility and understand Government Resolutions in your preferred language.": "Discover government schemes, check your eligibility and understand Government Resolutions in your preferred language.",
            "Get Started →": "Get Started →",
            "Learn More": "Learn More",
            "Simple • Smart • Accessible • Multilingual": "Simple • Smart • Accessible • Multilingual",
            "ABOUT OUR PLATFORM": "ABOUT OUR PLATFORM",
            "Government Schemes Made Easier": "Government Schemes Made Easier",
            "SchemeMitra AI helps citizens discover suitable government schemes based on their personal information and understand eligibility conditions in simple language.": "SchemeMitra AI helps citizens discover suitable government schemes based on their personal information and understand eligibility conditions in simple language.",
            "WHAT WE OFFER": "WHAT WE OFFER",
            "Explore Our Features": "Explore Our Features",
            "Scheme Recommendation": "Scheme Recommendation",
            "Discover schemes based on your profile.": "Discover schemes based on your profile.",
            "Eligibility Checker": "Eligibility Checker",
            "Understand whether you meet scheme conditions.": "Understand whether you meet scheme conditions.",
            "AI GR Reader": "AI GR Reader",
            "Understand Government Resolution documents.": "Understand Government Resolution documents.",
            "GR Comparison": "GR Comparison",
            "Compare old and new Government Resolutions.": "Compare old and new Government Resolutions.",
            "Eligibility Gap Analyzer": "Eligibility Gap Analyzer",
            "Identify missing eligibility information.": "Identify missing eligibility information.",
            "AI Assistant": "AI Assistant",
            "Ask questions and get simple explanations.": "Ask questions and get simple explanations.",
            "Your Language, Your Convenience": "Your Language, Your Convenience",
            "Designed for access in English, Marathi and Hindi.": "Designed for access in English, Marathi and Hindi.",
            "Making Government Schemes Easier to Understand.": "Making Government Schemes Easier to Understand.",
            "Home": "Home",
            "About": "About",
            "Features": "Features",
            "Contact": "Contact",
            "Login": "Login",
            "Register": "Register"
        },

        mr: {
            "YOUR DIGITAL GOVERNMENT SCHEME ASSISTANT": "तुमचा डिजिटल सरकारी योजना सहाय्यक",
            "Find the Right Government Scheme for": "तुमच्यासाठी योग्य सरकारी योजना शोधा",
            "You.": "तुमच्यासाठी.",
            "Discover government schemes, check your eligibility and understand Government Resolutions in your preferred language.": "सरकारी योजना शोधा, तुमची पात्रता तपासा आणि शासन निर्णय सोप्या भाषेत समजून घ्या.",
            "Get Started →": "सुरुवात करा →",
            "Learn More": "अधिक जाणून घ्या",
            "Simple • Smart • Accessible • Multilingual": "सोपे • स्मार्ट • सुलभ • बहुभाषिक",
            "ABOUT OUR PLATFORM": "आमच्या प्लॅटफॉर्मबद्दल",
            "Government Schemes Made Easier": "सरकारी योजना आता अधिक सोप्या",
            "SchemeMitra AI helps citizens discover suitable government schemes based on their personal information and understand eligibility conditions in simple language.": "SchemeMitra AI नागरिकांना त्यांच्या माहितीनुसार योग्य सरकारी योजना शोधण्यास आणि पात्रतेच्या अटी सोप्या भाषेत समजून घेण्यास मदत करते.",
            "WHAT WE OFFER": "आमच्या सुविधा",
            "Explore Our Features": "आमच्या सुविधा जाणून घ्या",
            "Scheme Recommendation": "योजना शिफारस",
            "Discover schemes based on your profile.": "तुमच्या प्रोफाइलनुसार योजना शोधा.",
            "Eligibility Checker": "पात्रता तपासणी",
            "Understand whether you meet scheme conditions.": "तुम्ही योजनेच्या अटी पूर्ण करता का ते तपासा.",
            "AI GR Reader": "AI शासन निर्णय वाचक",
            "Understand Government Resolution documents.": "शासन निर्णय सोप्या भाषेत समजून घ्या.",
            "GR Comparison": "शासन निर्णय तुलना",
            "Compare old and new Government Resolutions.": "जुने आणि नवीन शासन निर्णय यांची तुलना करा.",
            "Eligibility Gap Analyzer": "पात्रता त्रुटी विश्लेषण",
            "Identify missing eligibility information.": "पात्रतेसाठी आवश्यक असलेली अपूर्ण माहिती शोधा.",
            "AI Assistant": "AI सहाय्यक",
            "Ask questions and get simple explanations.": "प्रश्न विचारा आणि सोपी उत्तरे मिळवा.",
            "Your Language, Your Convenience": "तुमची भाषा, तुमची सोय",
            "Designed for access in English, Marathi and Hindi.": "इंग्रजी, मराठी आणि हिंदी भाषांमध्ये उपलब्ध.",
            "Making Government Schemes Easier to Understand.": "सरकारी योजना समजून घेणे आता सोपे.",
            "Home": "मुख्यपृष्ठ",
            "About": "आमच्याबद्दल",
            "Features": "वैशिष्ट्ये",
            "Contact": "संपर्क",
            "Login": "लॉगिन",
            "Register": "नोंदणी"
        },

        hi: {
            "YOUR DIGITAL GOVERNMENT SCHEME ASSISTANT": "आपका डिजिटल सरकारी योजना सहायक",
            "Find the Right Government Scheme for": "अपने लिए सही सरकारी योजना खोजें",
            "You.": "आपके लिए।",
            "Discover government schemes, check your eligibility and understand Government Resolutions in your preferred language.": "सरकारी योजनाएँ खोजें, अपनी पात्रता जाँचें और सरकारी प्रस्तावों को सरल भाषा में समझें।",
            "Get Started →": "शुरू करें →",
            "Learn More": "और जानें",
            "Simple • Smart • Accessible • Multilingual": "सरल • स्मार्ट • सुलभ • बहुभाषी",
            "ABOUT OUR PLATFORM": "हमारे प्लेटफॉर्म के बारे में",
            "Government Schemes Made Easier": "सरकारी योजनाएँ अब आसान",
            "SchemeMitra AI helps citizens discover suitable government schemes based on their personal information and understand eligibility conditions in simple language.": "SchemeMitra AI नागरिकों को उनकी जानकारी के आधार पर सही सरकारी योजनाएँ खोजने और पात्रता की शर्तें सरल भाषा में समझने में मदद करता है।",
            "WHAT WE OFFER": "हमारी सुविधाएँ",
            "Explore Our Features": "हमारी सुविधाएँ देखें",
            "Scheme Recommendation": "योजना सुझाव",
            "Discover schemes based on your profile.": "अपनी प्रोफाइल के अनुसार योजनाएँ खोजें।",
            "Eligibility Checker": "पात्रता जाँच",
            "Understand whether you meet scheme conditions.": "जाँचें कि आप योजना की शर्तें पूरी करते हैं या नहीं।",
            "AI GR Reader": "AI सरकारी प्रस्ताव रीडर",
            "Understand Government Resolution documents.": "सरकारी प्रस्तावों को सरल भाषा में समझें।",
            "GR Comparison": "सरकारी प्रस्ताव तुलना",
            "Compare old and new Government Resolutions.": "पुराने और नए सरकारी प्रस्तावों की तुलना करें।",
            "Eligibility Gap Analyzer": "पात्रता कमी विश्लेषक",
            "Identify missing eligibility information.": "पात्रता से जुड़ी अधूरी जानकारी पहचानें।",
            "AI Assistant": "AI सहायक",
            "Ask questions and get simple explanations.": "सवाल पूछें और सरल जवाब पाएँ।",
            "Your Language, Your Convenience": "आपकी भाषा, आपकी सुविधा",
            "Designed for access in English, Marathi and Hindi.": "अंग्रेज़ी, मराठी और हिंदी में उपलब्ध।",
            "Making Government Schemes Easier to Understand.": "सरकारी योजनाओं को समझना अब आसान।",
            "Home": "होम",
            "About": "हमारे बारे में",
            "Features": "विशेषताएँ",
            "Contact": "संपर्क",
            "Login": "लॉगिन",
            "Register": "रजिस्टर"
        }
    };


    // Save original English text once, then translate
    function prepareLanguageElements() {
        document.querySelectorAll("body *").forEach(function (element) {

            if (element.children.length === 0 && element.textContent.trim()) {
                if (!element.dataset.originalText) {
                    element.dataset.originalText = element.textContent.trim();
                }
            }
        });
    }

    window.changeLanguage = function (language) {

        const selectedTranslations = translations[language];

        if (!selectedTranslations) {
            return;
        }

        prepareLanguageElements();

        document.querySelectorAll("body *").forEach(function (element) {

            if (element.children.length === 0) {

                const originalText = element.dataset.originalText;

                if (originalText && selectedTranslations[originalText]) {
                    element.textContent = selectedTranslations[originalText];
                } else if (originalText) {
                    element.textContent = originalText;
                }
            }
        });

        document.documentElement.lang = language;
    };

});


// =====================================
// 6. LOGOUT
// =====================================

function logout() {
    window.location.href = "/logout";
}