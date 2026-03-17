import numpy as np
import streamlit as st
import pickle

loadfile=pickle.load(open('heartdisease.sav','rb'))

def prediction(input_data):
    # input_data=(52,1,2,172,199,1,1,162,0,0.5,2,0,3)
    dataasarray=np.asarray(input_data)
    reshaped_data=dataasarray.reshape(1,-1)
    z=loadfile.predict(reshaped_data)

    if(z[0]==0):
     return 'Person is Healthy'
    
    else:
     return 'Person have Heart Disease'
     
     
def main():
    
    st.title('Healthy or Non Healthy Heart prediction')
    #age	sex	cp	trestbps	chol	fbs	restecg	thalach	exang	oldpeak	slope	ca	thal
    age=st.text_input('Age')
    sex = st.selectbox("Sex", ["Male", "Female"])

    if sex == "Male":
     sex = 1
    else:
     sex = 0
    
    cp= st.selectbox(
    "Chest Pain Type",
    ["Typical Angina","Atypical Angina","Non-anginal Pain","Asymptomatic"])

    cp_map = { 
    "Typical Angina":0,
    "Atypical Angina":1,
    "Non-anginal Pain":2,
    "Asymptomatic":3}
    
    cp = cp_map[cp]
    
    trestbps=st.text_input('Resting Blood Pressure')
    chol=st.text_input('Cholesterol')
    fbs=st.text_input('Fasting Blood Sugar')
    restecg=st.text_input('Resting Electrocardiographic Results')
    thalach=st.text_input('Maximum Heart Rate Achieved')
    exang=st.selectbox('Exercise Induced Angina',['Yes','No'])
    if exang == 'Yes':
        exang=1
    else:
        exang=0
        
    oldpeak=st.text_input('oldpeak')
    slope=st.text_input('slope')
    ca=st.text_input('ca')
    thal=st.text_input('thal')
    
    ecg=''
    
    if(st.button('Test Result')):
        ecg=prediction([float(age),float(sex),float(cp),float(trestbps),float(chol),float(fbs),float(restecg),float(thalach),float(exang),float(oldpeak),float(slope),float(ca),float(thal)])
        
    st.success(ecg)

if __name__ == '__main__':
    main()

