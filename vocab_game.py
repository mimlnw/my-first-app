
import time
import random
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")
st.subheader("🍎 Fruits & 🎒 Objects and Supplies")
st.write("สุ่มคำศัพท์ 10 ข้อ ห้ามซ้ำกัน มีเวลา 30 วินาที")

# ----------------------------------------------------
# 1. คลังคำศัพท์ พร้อม Emoji
# ----------------------------------------------------

vocabulary = {
    "Apple": "🍎",
    "Green Apple": "🍏",
    "Banana": "🍌",
    "Orange": "🍊",
    "Lemon": "🍋",
    "Grapes": "🍇",
    "Strawberry": "🍓",
    "Blueberry": "🫐",
    "Watermelon": "🍉",
    "Pineapple": "🍍",
    "Mango": "🥭",
    "Peach": "🍑",
    "Cherry": "🍒",
    "Coconut": "🥥",
    "Avocado": "🥑",
    "Pencil": "✏️",
    "Pen": "🖊️",
    "Ruler": "📏",
    "Books": "📚",
    "Scissors": "✂️",
    "Backpack": "🎒",
    "Glasses": "👓",
    "Key": "🔑",
    "Alarm Clock": "⏰",
    "Car": "🚗",
    "Balloon": "🎈",
    "Gift": "🎁",
    "Phone": "📱",
    "Laptop": "💻",
    "Bulb": "💡"
}


# ----------------------------------------------------
# 2. ฟังก์ชันสร้างคำใบ้
# เปิดตัวอักษรเพิ่ม 2-3 ตัว
# ----------------------------------------------------

def make_hint(word):

    result = []

    for w in word.split():

        # จำนวนตัวอักษรที่เปิดเพิ่ม
        reveal = random.randint(2, 3)

        # สุ่มตำแหน่งตัวอักษรที่จะเปิด
        positions = set(
            random.sample(
                range(len(w)),
                min(reveal, len(w))
            )
        )

        hint = ""

        for i, char in enumerate(w):

            if i == 0 or i in positions:
                hint += char
            else:
                hint += "_"

        result.append(" ".join(hint))

    return " / ".join(result)


# ----------------------------------------------------
# 3. กำหนดค่าเริ่มต้น
# ----------------------------------------------------

if "questions" not in st.session_state:
    st.session_state.questions = []

if "start" not in st.session_state:
    st.session_state.start = None

if "is_ended" not in st.session_state:
    st.session_state.is_ended = False


# ----------------------------------------------------
# 4. ฟังก์ชันเริ่มเกมใหม่
# ----------------------------------------------------

def reset_game():

    # สุ่มคำศัพท์ 10 คำ ไม่ซ้ำกัน
    st.session_state.questions = random.sample(
        list(vocabulary.keys()), 10
    )

    # สร้างคำใบ้ใหม่
    st.session_state.hints = {
        word: make_hint(word)
        for word in st.session_state.questions
    }

    # ล้างคำตอบเก่า
    for i in range(10):
        key = f"ans{i+1}"
        if key in st.session_state:
            del st.session_state[key]

    st.session_state.start = time.time()
    st.session_state.is_ended = False


# ----------------------------------------------------
# 5. Dialog แสดงผลคะแนน
# ----------------------------------------------------

@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog():

    st.balloons()

    score = 0

    for i, word in enumerate(
        st.session_state.questions
    ):

        user_answer = st.session_state.get(
            f"ans{i+1}", ""
        ).strip().lower()

        if user_answer == word.lower():

            st.success(
                f"✅ ข้อ {i+1}: ถูกต้อง!"
            )
            score += 1

        else:

            st.error(
                f"❌ ข้อ {i+1}: "
                f"คุณตอบ {user_answer or 'ไม่ได้ตอบ'} "
                f"| เฉลย: {vocabulary[word]} {word}"
            )

    st.divider()

    st.info(f"🏆 ได้คะแนนรวม: {score} / 10 คะแนน")

    if score == 10:
        st.success("🎉 You win! เก่งมาก!")
    else:
        st.error("💀 You lose! พยายามใหม่นะ")

    if st.button("🔄 เล่นอีกครั้ง", use_container_width=True):
        reset_game()
        st.rerun()


# ----------------------------------------------------
# 6. ปุ่มเริ่มเกม
# ----------------------------------------------------

st.button(
    "🎮 เริ่มเล่นเกม",
    on_click=reset_game,
    use_container_width=True
)


# ----------------------------------------------------
# 7. แสดงเวลานับถอยหลัง
# ----------------------------------------------------

if (
    st.session_state.start is not None
    and not st.session_state.is_ended
):

    time_left = int(
        30 - (time.time() - st.session_state.start)
    )

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()


st.divider()


# ----------------------------------------------------
# 8. แสดงคำถาม 10 ข้อ พร้อม Emoji
# ----------------------------------------------------

if st.session_state.questions:

    st.subheader("✏️ เติมคำศัพท์ให้ถูกต้อง")

    for i, word in enumerate(
        st.session_state.questions
    ):

        emoji = vocabulary[word]
        hint = st.session_state.hints[word]

        st.text_input(
            f"ข้อ {i+1}: {emoji}  {hint}",
            key=f"ans{i+1}",
            disabled=st.session_state.is_ended
        )


# ----------------------------------------------------
# 9. ปุ่มส่งคำตอบ
# ----------------------------------------------------

if (
    st.session_state.start is not None
    and not st.session_state.is_ended
):

    if st.button(
        "📥 ส่งคำตอบ",
        use_container_width=True
    ):

        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()


# ----------------------------------------------------
# 10. แสดงผลคะแนน
# ----------------------------------------------------

if st.session_state.is_ended:
    show_result_dialog()


st.divider()

st.write("นายนันท์มนัส แก้วทอง เลขที่ 8 ม.4/5")



