# Ella: "not me". Ben: "Gil did it". Gil: "Ella did it". Exactly one lies.
sols=[]
for culprit in "EBG":
    st=[culprit!="E", culprit=="G", culprit=="E"]
    if st.count(False)==1: sols.append((culprit,"EBG"[st.index(False)]))
print("Q7 (culprit, liar):",sols)
assert sols==[("G","G")]
