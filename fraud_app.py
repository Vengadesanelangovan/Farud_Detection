import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# =========================
# Fraud Detection App
# =========================

def main():
    st.title("💳 Fraud Detection App")
    st.write("Upload a dataset and test fraud detection with ML")

    # Upload CSV
    uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])
    if uploaded_file is not None:
        data = pd.read_csv(uploaded_file)
        st.subheader("📊 Dataset Preview")
        st.write(data.head())

        # Select target column
        target_col = st.selectbox("Select target column (fraud label)", data.columns)

        if target_col:
            X = data.drop(columns=[target_col])
            y = data[target_col]

            # Train/Test Split
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )

            # ------------------ PREPROCESSING ------------------
            # Handle missing values
            X_train = X_train.fillna(0)
            X_test = X_test.fillna(0)

            # Encode categorical features
            label_encoders = {}
            for col in X_train.select_dtypes(include=['object']).columns:
                le = LabelEncoder()
                X_train[col] = le.fit_transform(X_train[col].astype(str))
                X_test[col] = le.transform(X_test[col].astype(str))
                label_encoders[col] = le

            # Ensure target is numeric
            if y_train.dtypes == 'object' or str(y_train.dtypes).startswith('category'):
                y_train = y_train.astype('category').cat.codes
                y_test = y_test.astype('category').cat.codes
            else:
                y_train = y_train.astype(int)
                y_test = y_test.astype(int)
            # ---------------------------------------------------

            # Model Training
            clf = RandomForestClassifier()
            clf.fit(X_train, y_train)

            acc = clf.score(X_test, y_test)
            st.success(f"✅ Model trained successfully! Accuracy: {acc:.2f}")

            # User Prediction
            st.subheader("🔮 Test Prediction")
            sample = {}
            for col in X.columns:
                if col in label_encoders:  # categorical feature
                    options = list(label_encoders[col].classes_)
                    val = st.selectbox(f"Select value for {col}", options)
                    sample[col] = label_encoders[col].transform([val])[0]
                else:  # numeric feature
                    val = st.number_input(
                        f"Enter value for {col}",
                        float(X[col].min()),
                        float(X[col].max()),
                        float(X[col].mean())
                    )
                    sample[col] = val

            if st.button("Predict"):
                input_df = pd.DataFrame([sample])
                pred = clf.predict(input_df)
                st.write("Fraud" if pred[0] == 1 else "Not Fraud")


if __name__ == "__main__":
    main()
