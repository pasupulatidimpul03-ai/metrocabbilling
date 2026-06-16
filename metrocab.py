import streamlit as st
st.title("METRO+CAB BOOKING")
#metro station list
stations=[
    "JNTUH",
    "LBNagar",
    "MYP",
    "SRNagar"
]
from_station=st.selectbox("From station",stations)
to_station=st.selectbox("To station",stations)
tickets=st.number_input("number of tickets",min_value=1,value=1)
need_cab=st.radio("do you need cab?", 
                 ["yes","no"],index=None)
cab_destination=""
cab_fare=0
if need_cab=="yes":
    cab_destination=st.text_input("destination")
    cab_fare=130
if st.button("book"):
    if from_station==to_station:
        st.error("both stations are same")
    else:
        metro_fare=30 * tickets
        total_fare=metro_fare+cab_fare
        st.success("booking done")
        st.subheader("***bill details***")
        st.write(f"From station:{from_station}")
        st.write(f"to station:{to_station}")
        st.write(f"number of tickets :{tickets}")
        st.write(f"cab_destination:{cab_destination}")
        st.write(f"metro fare:{metro_fare}")
        st.write(f"cab fare:{cab_fare}")
        st.write(f"total fare:{total_fare}")

