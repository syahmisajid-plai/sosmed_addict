import pickle
import pandas as pd

# === Muat model dan encoder (sekali saja) ===
with open("models/stage1_addiction_regressor.pkl", "rb") as f:
    reg = pickle.load(f)
with open("models/stage2_academic_classifier.pkl", "rb") as f:
    clf = pickle.load(f)
with open("models/label_encoders.pkl", "rb") as f:
    encoders = pickle.load(f)


def predict_addiction(
    age, gender, academic, country, usage, platform, sleep, relationship, conflicts
):
    # Siapkan data baru
    new_data = pd.DataFrame(
        [
            {
                "Age": age,
                "Gender": gender,
                "Academic_Level": academic,
                "Country": country,
                "Avg_Daily_Usage_Hours": usage,
                "Most_Used_Platform": platform,
                "Sleep_Hours_Per_Night": sleep,
                "Relationship_Status": relationship,
                "Conflicts_Over_Social_Media": conflicts,
                # Default mental health score, misal 4 (atau bisa ditambahkan input nanti)
                "Mental_Health_Score": 4,
            }
        ]
    )

    # Encode kategori
    for col, enc in encoders.items():
        new_data[col] = enc.transform(new_data[col].astype(str))

    # Stage 1: prediksi skor kecanduan
    X1 = [
        "Age",
        "Gender",
        "Academic_Level",
        "Country",
        "Avg_Daily_Usage_Hours",
        "Most_Used_Platform",
        "Sleep_Hours_Per_Night",
        "Relationship_Status",
        "Conflicts_Over_Social_Media",
    ]
    new_data["Addicted_Score_Pred"] = reg.predict(new_data[X1])

    # Stage 2: prediksi dampak akademik
    X2 = [
        "Addicted_Score_Pred",
        "Sleep_Hours_Per_Night",
        "Mental_Health_Score",
        "Conflicts_Over_Social_Media",
    ]
    academic_pred = clf.predict(new_data[X2])[0]

    return round(new_data["Addicted_Score_Pred"][0], 2), (
        "Yes" if academic_pred == 1 else "No"
    )
