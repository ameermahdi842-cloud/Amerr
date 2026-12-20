import json

class KayanAgent:
    def __init__(self, name="كيان"):
        self.name = name
        self.memory = []
        self.concepts = {
            "تحليل المعنى": "سؤال",
            "استكشاف الاحتمالات": "فكرة",
            "تحديد السبب الجذري": "مشكلة"
        }

    def think(self, user_input):
        cleaned = user_input.strip()
        words = cleaned.split()
        lower = cleaned.lower()

        if "?" in lower or "كيف" in lower:
            category = "سؤال"
        elif any(k in lower for k in ["مشكلة", "خطأ", "صعب", "فشل"]):
            category = "مشكلة"
        else:
            category = "فكرة"

        thought = {
            "category": category,
            "input": cleaned
        }
        self.memory.append(thought)
        return thought

st.title(
            "وكيل كيان أمير")
st.write(
            "أهلاً بك! أنا الوكيل كيان، مصمم للتفكير والتحليل.")

user_input = st.text_input("اطرح سؤالك أو فكرتك:")

if user_input:
    agent = KayanAgent()
    result = agent.think(user_input)
    st.write("---")
    st.write(f"التحليل والتصنيف: **{result['category']}**")
    st.write(
              f"المدخل: {result['input']}")
