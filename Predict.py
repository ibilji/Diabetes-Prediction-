import numpy as np
import sklearn
import pickle
import streamlit as st

st.title('DIABETES PREDICTION')

loaded_model=pickle.load(open('Diabetesmodel.pkl','rb'))

def Disease(input_data):
    input_data_as_numpy_array=np.asarray(input_data)
    input_reshape=input_data_as_numpy_array.reshape(1,-1)

    prediction=loaded_model.predict(input_reshape)

    if(prediction[0]==0):
        return st.success("The person does not have Diabetes")
    else:
        return st.error("The person has Diabetes")
def main():

    st.write("Prediction Model")

    BMI=st.number_input("Enter Body Mass Index")

    Insulin=st.number_input("Enter Insulin",step=2)

    Glucose=st.number_input("Enter Glucose",step=3)

    Age=st.number_input("Enter your Age",step=4)


    diagnosis=''

    if st.button('PREDICT'):
        diagnosis=Disease([Glucose,Insulin,BMI,Age])


if __name__=='__main__':
    main()
