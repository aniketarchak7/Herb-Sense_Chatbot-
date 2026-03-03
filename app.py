from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ---- Knowledge base ----
HERB_INFO = {
  "tulsi": "Used in Ayurveda for colds, cough, stress relief; leaves have antibacterial and adaptogenic properties.",
  "neem": "Bitter leaves used for skin issues, dental care, and as a natural pesticide; strong antimicrobial properties.",
  "aloe vera": "Gel used for burns, skin hydration, and digestive support; has anti-inflammatory polysaccharides.",
  "ashwagandha": "Adaptogen for stress, sleep, and vitality; roots contain withanolides.",
  "turmeric": "Curcumin-rich rhizome; anti-inflammatory and antioxidant; used for joints and skin.",
  "ginger": "Stimulates digestion, relieves nausea and colds; contains gingerols with anti-inflammatory effects.",
  "amla": "Rich in vitamin C; boosts immunity, improves hair and skin health, and supports digestion.",
  "brahmi": "Improves memory, concentration, and reduces anxiety; known as a brain tonic in Ayurveda.",
  "shatavari": "Supports female reproductive health and lactation; root has phytoestrogenic properties.",
  "giloy": "Boosts immunity and detoxifies the body; used for fever and infections.",
  "bhringraj": "Promotes hair growth and prevents premature greying; supports liver health.",
  "haritaki": "Used for digestion, detoxification, and longevity; one of the ingredients in Triphala.",
  "bibhitaki": "Supports respiratory and digestive health; also part of Triphala formulation.",
  "triphala": "Blend of three fruits (Amla, Haritaki, Bibhitaki); aids digestion and detoxification.",
  "sandalwood": "Cooling and aromatic; used for skin care, stress relief, and meditation.",
  "lemongrass": "Used in teas for digestion and relaxation; has antifungal and antioxidant properties.",
  "peppermint": "Relieves headaches, nausea, and indigestion; contains menthol for cooling effect.",
  "cinnamon": "Spice with antimicrobial and anti-diabetic properties; improves blood sugar control.",
  "clove": "Used for toothache, cough, and digestion; has eugenol with anesthetic properties.",
  "cardamom": "Aromatic spice that aids digestion and freshens breath; used in Ayurveda for detox.",
  "fenugreek": "Seeds used for diabetes, lactation, and digestion; rich in fiber and saponins.",
  "coriander": "Leaves and seeds aid digestion and detox; have antioxidant properties.",
  "black pepper": "Enhances bioavailability of nutrients; aids digestion and relieves cough.",
  "cumin": "Improves digestion and immunity; contains cuminaldehyde and antioxidants.",
  "fennel": "Soothes the stomach and reduces bloating; helps digestion and menstrual discomfort.",
  "garlic": "Reduces cholesterol and blood pressure; contains allicin with antibacterial effects.",
  "onion": "Rich in sulfur compounds; boosts immunity and supports heart health.",
  "mint": "Cools the body, aids digestion, and freshens breath; used in teas and remedies.",
  "lemons": "Rich in vitamin C; supports immunity and detoxification.",
  "guava leaves": "Used for diarrhea and blood sugar control; have antimicrobial compounds.",
  "curry leaves": "Support hair growth and liver health; rich in antioxidants.",
  "tamarind": "Used for digestion and skin care; pulp has tartaric acid and antioxidants.",
  "basil": "Aromatic herb for digestion and stress relief; contains eugenol and rosmarinic acid.",
  "moringa": "Rich in vitamins, minerals, and antioxidants; supports immunity and energy.",
  "gotu kola": "Enhances memory and wound healing; supports nervous system health.",
  "kalmegh": "Used for liver detoxification and fever; strong bitter and hepatoprotective herb.",
  "jatamansi": "Calms the mind, aids sleep, and reduces anxiety; used for mental wellness.",
  "vetiver": "Cooling herb for fevers and skin irritation; aromatic root oil used in perfumes.",
  "henna": "Natural dye with cooling and antifungal properties; used for hair and skin.",
  "bael": "Fruit pulp aids digestion and relieves diarrhea; used in summer cooling drinks.",
  "arjuna": "Strengthens heart muscles and improves circulation; bark rich in tannins.",
  "gokshura": "Used for urinary health and male vitality; contains steroidal saponins.",
  "punarnava": "Supports kidney and liver detox; used for swelling and urinary issues.",
  "manjistha": "Blood purifier; used for skin conditions and detoxification.",
  "sarpagandha": "Used for hypertension and insomnia; roots contain reserpine alkaloid.",
  "shankhpushpi": "Enhances memory, focus, and reduces anxiety; used as a brain tonic.",
  "vidanga": "Used to treat intestinal worms and improve digestion.",
  "karela": "Bitter melon that helps control blood sugar and purifies blood.",
  "tulsi seeds": "Used for cooling the body and digestion; form gel when soaked in water.",
  "bhumi amla": "Supports liver health; used for jaundice and hepatitis.",
  "kutki": "Liver tonic with antioxidant and anti-inflammatory effects.",
  "patharchatta": "Used for kidney stones and wound healing; leaves have anti-inflammatory compounds.",
  "hing": "Asafoetida used for digestion and gas relief; antimicrobial resin from roots.",
  "camphor": "Used in chest rubs for cold; antimicrobial and aromatic compound.",
  "licorice": "Soothes throat and ulcers; has glycyrrhizin with anti-inflammatory action.",
  "nutmeg": "Used for digestion, sleep aid, and as a mild aphrodisiac.",
  "ajwain": "Seeds relieve indigestion, gas, and colic; have thymol-rich essential oil.",
  "anise": "Used for cough, digestion, and colic relief; aromatic carminative seed.",
  "bay leaf": "Aids digestion and supports respiratory health; rich in cineol oil.",
  "saffron": "Improves mood, complexion, and digestion; high in crocin antioxidants.",
  "rose petals": "Used for cooling and skin toning; aromatic and mild laxative.",
  "hibiscus": "Flower used for hair growth and blood pressure regulation.",
  "lotus": "Promotes tranquility; used in skincare and cooling tonics.",
  "asoka": "Supports female reproductive health and balances hormones.",
  "mulethi": "Soothes throat, cough, and stomach ulcers; sweet root herb.",
  "bhallataka": "Used for arthritis and skin disorders; strong anti-inflammatory effects.",
  "trikatu": "Blend of black pepper, long pepper, and ginger; boosts metabolism.",
  "long pepper": "Enhances digestion and respiratory function; used in Ayurvedic formulations.",
  "devil’s trumpet": "Used externally for pain relief; contains tropane alkaloids (toxic if ingested).",
  "datura": "Used externally for pain and asthma; must be used cautiously due to toxicity.",
  "tulsi oil": "Extract used for aromatherapy, skin, and stress relief.",
  "indian gooseberry": "Another name for amla; boosts immunity and hair health.",
  "bamboo": "Used for joint and bone health; shoots are edible and fibrous.",
  "betel leaf": "Used for digestion and mouth freshness; contains antiseptic oils.",
  "black cumin": "Nigella seeds boost immunity and digestion; known as kalonji.",
  "carom seeds": "Aid digestion, reduce acidity, and relieve gas.",
  "mustard seeds": "Stimulate appetite and improve blood circulation.",
  "sesame": "Seeds used for skin and bone strength; rich in calcium and oils.",
  "flaxseed": "Rich in omega-3 fatty acids; supports heart and skin health.",
  "sunflower": "Seeds are nutritious and anti-inflammatory; oil used in skincare.",
  "kokum": "Cooling fruit used for digestion and summer drinks; antioxidant-rich.",
  "papaya": "Fruit and leaves aid digestion and platelet count; contains papain enzyme.",
  "banana stem": "Supports kidney health and urinary cleansing.",
  "drumstick": "Pods rich in iron and vitamins; supports immunity and energy.",
  "beetroot": "Rich in folate and antioxidants; improves blood circulation.",
  "lemon grass oil": "Used in aromatherapy and for antifungal treatments.",
  "turmeric oil": "Topical antioxidant and anti-inflammatory; used for skin.",
  "suranjan": "Used for gout and joint pains; contains colchicine alkaloid.",
  "guduchi": "Another name for giloy; immunity booster and detoxifier.",
  "pippali": "Long pepper variety; used for cough, digestion, and metabolism.",
  "ritha": "Soapnut used as natural cleanser for hair and clothes.",
  "shikakai": "Natural shampoo herb; promotes hair growth and scalp health.",
  "aritha": "Same as reetha; used in herbal hair care products.",
  "karanja": "Used for skin diseases and as a natural pesticide.",
  "castor": "Seeds produce oil used for constipation and hair care.",
  "jatropa": "Seeds yield biofuel; oil used externally for pain.",
  "guggul": "Resin used for cholesterol management and joint support.",
  "bal": "Used for strength and muscle tone; found in Ayurvedic tonics.",
  "vidari kand": "Used for stamina, fertility, and vitality.",
  "kaunch beej": "Used for male fertility and nervous system health.",
  "shilajit": "Mineral resin used for energy, stamina, and anti-aging.",
  "trivrit": "Purgative herb used for detox and constipation relief.",
  "yastimadhu": "Same as licorice; used for throat and digestion.",
  "chitrak": "Stimulates digestion and metabolism; used for obesity and detox."
}



@app.route('/')
def index():
    return render_template('index.html')  # your chatbot UI

@app.route('/api/chat', methods=['POST'])
def api_chat():
    data = request.get_json(force=True)
    user_text = (data.get('message') or '').strip().lower()

    if not user_text:
        reply = "Hi! Please type a herb name (e.g.,Tulsi, Neem, Aloe Vera, Ashwagandha, "
        "Turmeric, Ginger, Amla, Brahmi, Shatavari, Giloy, Bhringraj, Haritaki, "
        "Bibhitaki, Triphala, Sandalwood, Lemongrass, Peppermint, Cinnamon, Clove, "
        "Cardamom, Fenugreek, Coriander, Black Pepper, Cumin, Fennel, Garlic, Onion, "
        "Mint, Lemon, Guava Leaves, Curry Leaves, Tamarind, Basil, Moringa, Gotu Kola, "
        "Kalmegh, Jatamansi, Vetiver, Henna, Bael, Arjuna, Gokshura, Punarnava, "
        "Manjistha, Sarpagandha, Shankhpushpi, Vidanga, Karela, Tulsi Seeds, "
        "Bhumi Amla, Kutki, Patharchatta, Hing, Camphor, Licorice, Nutmeg, Ajwain, "
        "Anise, Bay Leaf, Saffron, Rose Petals, Hibiscus, Lotus, Asoka, Mulethi, "
        "Bhallataka, Trikatu, Long Pepper, Datura, Tulsi Oil, Indian Gooseberry, "
        "Bamboo, Betel Leaf, Black Cumin, Carom Seeds, Mustard Seeds, Sesame, "
        "Flaxseed, Sunflower, Kokum, Papaya, Banana Stem, Drumstick, Beetroot, "
        "Lemongrass Oil, Turmeric Oil, Suranjan, Guduchi, Pippali, Ritha, "
        "Shikakai, Aritha, Karanja, Castor, Jatropa, Guggul, Bal, Vidari Kand, "
        "Kaunch Beej, Shilajit, Trivrit, Yastimadhu, Chitrak)."
    else:
        reply = HERB_INFO.get(user_text, 
            "❌ Sorry, I only know about Tulsi, Neem, Aloe Vera, Ashwagandha, and Turmeric.")

    return jsonify({"reply": reply})

@app.route('/api/health')
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
