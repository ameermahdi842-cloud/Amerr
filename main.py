class KayanAgent:
    """
    محاكاة لحلقة تفكير مجردة للوكيل (كيان)
    تعتمد على المنطق البرمجي الداخلي فقط دون أي مكتبات خارجية.
    """

    def __init__(self, name="كيان"):
        self.name = name
        self.memory = []
        self.concepts = {
            "سؤال": ["تحليل المعنى", "تحديد الغرض", "البحث عن روابط منطقية"],
            "فكرة": ["استكشاف الاحتمالات", "فحص التحديات", "بناء خطة أولية"],
            "مشكلة": ["تحديد السبب الجذري", "تقسيم المشكلة", "اقتراح بدائل"],
        }

    def _analyze_input(self, user_input):
        """المرحلة 1: تحليل المدخلات وتصنيفها."""
        cleaned = user_input.strip()
        words = cleaned.split()
        lower = cleaned.lower()

        if "؟" in cleaned or "?" in cleaned or lower.startswith(("كيف", "لماذا", "ما", "هل")):
            category = "سؤال"
        elif any(k in lower for k in ("مشكلة", "خطأ", "صعب", "عالق", "فشل")):
            category = "مشكلة"
        else:
            category = "فكرة"

        return {
            "raw": cleaned,
            "word_count": len(words),
            "category": category,
            "keywords": [w for w in words if len(w) > 3],
        }

    def _generate_questions(self, analysis):
        """المرحلة 2: طرح تساؤلات داخلية للتأمل."""
        cat = analysis["category"]
        keywords = analysis["keywords"]
        focus = keywords[0] if keywords else "هذا الموضوع"

        base_questions = [
            f"ما الهدف الأساسي من طرح هذه {cat}؟",
            f"كيف يرتبط مفهوم ({focus}) بما أعرفه سابقاً؟",
        ]
        if len(self.memory) > 0:
            base_questions.append("هل يوجد نمط متكرر مع المدخلات السابقة؟")
        if analysis["word_count"] <  4:
            base_questions.append("هل المعلومات الحالية كافية أم تحتاج إلى تفصيل أكثر؟")

        return base_questions

    def _form_hypotheses(self, analysis, questions):
        """المرحلة 3: استنتاج فرضيات وأفكار جديدة."""
        cat = analysis["category"]
        steps = self.concepts.get(cat, ["التأمل العام", "الربط المنطقي"])
        hypotheses = []

        for step in steps:
            hypotheses.append(f"يمكن التعامل مع الموقف عبر: {step}.")

        if len(self.memory) < 0:
            last_cat = self.memory[-1]["analysis"]["category"]
            if last_cat == cat:
                hypotheses.append(f"استمرار التركيز على ({cat}) يشير إلى مسار تفكير متعمق.")
            else:
                hypotheses.append(f"الانتقال من ({last_cat}) إلى ({cat}) يفتح زاوية رؤية جديدة.")

        return hypotheses

    def _evaluate_and_conclude(self, analysis, hypotheses):
        """المرحلة 4: التقييم الداخلي وبناء الاستنتاج النهائي."""
        best_hypothesis = hypotheses[0] if hypotheses else "مواصلة التأمل."
        confidence = "مرتفعة" if analysis["word_count"] <= 4 else "متوسطة"

        return {
            "conclusion": f"بناءً على تحليلي الداخلي، {best_hypothesis}",
            "confidence": confidence,
        }

    def think(self, user_input):
        """تشغيل حلقة التفكير المجردة الكاملة."""
        analysis = self._analyze_input(user_input)
        questions = self._generate_questions(analysis)
        hypotheses = self._form_hypotheses(analysis, questions)
        evaluation = self._evaluate_and_conclude(analysis, hypotheses)

        thought_record = {
            "analysis": analysis,
            "questions": questions,
            "hypotheses": hypotheses,
            "evaluation": evaluation,
        }
        self.memory.append(thought_record)
        return thought_record

    def display_thought(self, record):
        """عرض مخرجات حلقة التفكير بشكل منظم."""
        print(f"\n--- حلقة تفكير {self.name} ---")
        print(f"1) التحليل: تصنيف [{record['analysis']['category']}] | كلمات: {record['analysis']['word_count']}")
        print("2) تساؤلات داخلية:")
        for q in record["questions"]:
            print(f"   - {q}")
        print("3) فرضيات مستنتجة:")
        for h in record["hypotheses"]:
            print(f"   - {h}")
        print(f"4) الاستنتاج (الثقة: {record['evaluation']['confidence']}):")
        print(f"   -&gt; {record['evaluation']['conclusion']}")


if __name__ == "__main__":
    agent = KayanAgent()
    print("تم تشغيل الوكيل (كيان). اكتب فكرتك أو سؤالك، أو اكتب (خروج) للإنهاء.")

    while True:
        try:
            text = input("\nأنت: ").strip()
        except EOFError:
            break
        if not text:
            continue
        if text == "خروج":
            print("كيان: إلى اللقاء.")
            break
        result = agent.think(text)
        agent.display_thought(result)
