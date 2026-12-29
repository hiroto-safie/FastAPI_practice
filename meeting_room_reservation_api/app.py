import streamlit as st
import datetime
import random
import requests
import json

url = "http://127.0.0.1:8000"

page = st.sidebar.selectbox("Choose your page", ["users", "rooms", "bookings"])

if page == "users":
  st.title("ユーザー登録画面")

  with st.form(key="user"):
    username: str = st.text_input("ユーザー名", max_chars=12)
    data = {
      "name": username
    }
    submit_button = st.form_submit_button("送信")

  if (submit_button):
    st.write("## レスポンス結果")
    res = requests.post(url + "/users", json.dumps(data))
    if res.status_code == 200:
      st.success("ユーザー登録完了")
    st.json(res.json())
    st.write(res.status_code)

elif page == "rooms":
  st.title("Sample App(Rooms Page)")

  with st.form(key="room"):
    room_id: int = random.randint(0, 100)
    room_name: str = st.text_input("部屋名", max_chars=12)
    capacity: int = st.number_input("店員", step=1)
    data = {
      "room_id": room_id,
      "room_name": room_name,
      "capacity": capacity
    }
    submit_button = st.form_submit_button("送信")

  if (submit_button):
    st.write("## レスポンス結果")
    res = requests.post(url + "/rooms", data=json.dumps(data))
    st.json(res.json())
    st.write(res.status_code)

elif page == "bookings":
  st.title("Sample App(Bookings Page)")
  
  with st.form(key="bookings"):
    booking_id: int = random.randint(0, 10000)
    user_id: int = random.randint(0, 100)
    room_id: int = random.randint(0, 100)
    booked_num: int = st.number_input("予約人数", step=1)
    date = st.date_input("日付を入力", min_value=datetime.date.today())
    start_time = st.time_input("開始時刻: ", value=datetime.time(hour=9, minute=0))
    end_time = st.time_input("終了時刻: ", value=datetime.time(hour=20, minute=0))
    data = {
      "booking_id": booking_id,
      "user_id": user_id,
      "room_id": room_id,
      "booked_num": booked_num,
      "start_datetime": datetime.datetime(
        year=date.year,
        month=date.month,
        day=date.day,
        hour=start_time.hour,
        minute=start_time.minute
      ).isoformat(),
      "end_datetime": datetime.datetime(
        year=date.year,
        month=date.month,
        day=date.day,
        hour=end_time.hour,
        minute=end_time.minute
      ).isoformat()
    }
    submit_button = st.form_submit_button("送信")

  if (submit_button):
    st.write("## レスポンス結果")
    res = requests.post(url + "/bookings", json.dumps(data))
    st.json(res.json())
    st.write(res.status_code)