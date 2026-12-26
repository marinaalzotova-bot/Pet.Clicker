# команда для запуска кода
# python3 -m streamlit run app.py
# шаг 1 зайти в файл app.py и написать там код
# шаг 2 запустить терминал
# шаг 3  скопировать вот это python -m streamlit run app.py и вставить ее в терминал и нажать enter

# ЕСЛИ ИЗМЕНИЛИ КОД И ХОТИМ ЕГО ПРОВЕРИТЬ 

# шаг 1 ctrl + s
# шаг 2 обновить сайт 
# НИ В КОЕМ СЛУЧАЕ НЕ ОТКРЫВАТЬ ТЕРМИНАЛ ЕЩЕ РАЗ И ПИСАТЬ ШАГ 3

import streamlit as st
import time 
from shop_pets import PETS 
from shop_New_Year import GIFTS


@st.fragment(run_every=1) #это цикл который работает раз в 1 сек 
def auto_click_loop(): #название функции 
    now = time.time()
    if st.session_state.autoclicker > 0 and (now - st.session_state.last_auto_tick) >= 1.0:#если у нас с тобой есть автоклик > 0 то функция запускается
        st.session_state.last_auto_tick = now
        st.session_state.score += st.session_state.autoclicker #прибавляет очки под силу автоклика
    st.metric(label="Очки", value=st.session_state.score) #рисует их

tab_game, tab_pets, tab_gifts = st.tabs(["игра", "питомцы", "подарки"]) 

with tab_game:
    st.title("Игра кликер") # big text 
    st.subheader('Добро пожаловать, тут вы можете убить и так дорогое вам время')
    st.write('И да, идите займитесь чем нибудь получше')
    st.divider() 

    if "last_auto_tick" not in st.session_state:
        st.session_state.last_auto_tick = time.time() 

    if "score" not in st.session_state: 
        st.session_state.score = 0 

    if "power_click" not in st.session_state: 
        st.session_state.power_click = 1 

    if "cost_shop_power_click" not in st.session_state: 
        st.session_state.cost_shop_power_click = st.session_state.power_click  * 10

    if "cost_shop_autoclicker" not in st.session_state: 
        st.session_state.cost_shop_autoclicker= 50 

    if "autoclicker" not in st.session_state: 
        st.session_state.autoclicker = 0 

    col1, col2, col3 = st.columns(3) 

    with col1:
        auto_click_loop()

    with col2:
        st.metric(label="сила клика ", value=st.session_state.power_click) 

    with col3:
        st.metric(label="автоклик", value= f"{st.session_state.autoclicker} очков ")

    if st.button('клик', use_container_width=True):
        st.session_state.score += st.session_state.power_click #new code
        st.rerun() 

    st.divider()

    st.subheader("Магазин улучшений")

    shop1, shop2 = st.columns(2)

    with shop1:
        st.metric(label = "сила клика", value= f"{st.session_state.cost_shop_power_click} очков ")
        if st.button('купить', use_container_width=True) and st.session_state.score >= st.session_state.cost_shop_power_click:
            st.session_state.power_click += 1 
            st.session_state.score -= st.session_state.cost_shop_power_click
            st.session_state.cost_shop_power_click = st.session_state.power_click * 10
            st.rerun()
        
    with shop2:
        st.metric(label = "авто клик", value= f"{st.session_state.cost_shop_autoclicker} очков ")
        if st.button('купить бота', use_container_width=True) and st.session_state.score >= st.session_state.cost_shop_autoclicker:
            st.session_state.autoclicker += 1
            st.session_state.score -= st.session_state.cost_shop_autoclicker
            st.session_state.cost_shop_autoclicker = (st.session_state.autoclicker + 1) * 50
            st.rerun()


with tab_pets:
    st.title("Магазин питомцев")
    st.caption(
        f"Баланс: {st.session_state.score} очков · "
        f"Общий автоклик: {st.session_state.autoclicker}/сек"
    )

    for pet_key, pet_info in PETS.items():
            with st.container(border=True):
                c_info, c_action = st.columns([3, 1.4], vertical_alignment="center")
                with c_info: 
                    st.markdown(
                        f"{pet_info['icon']} **{pet_info['name']}** · Куплено: **{pet_info['count']}**"
                    )
                    st.write(f"{pet_info['decs']}")
                    st.caption(
                        f"Доход: {pet_info['income']}/сек за каждого "  
                        f"(сейчас дают: +{pet_info['income'] * pet_info['count']} /сек)" 
                    )

                with c_action: 
                    if st.button(
                        f'Купить {pet_info["cost"]}',  
                        key=f"buy_pet_{pet_key}",
                        use_container_width=True
                    ):
                        if st.session_state.score >= pet_info['cost']:
                            st.session_state.score -= pet_info['cost']
                            pet_info['count'] += 1
                            pet_info['cost'] = int(pet_info['cost'] * 2)
                            st.session_state.autoclicker += pet_info['income']
                            st.rerun()
                        else:
                            st.toast("Не хватает очков на питомца!")


with tab_gifts:
    st.title("Магазин подарков")
    st.caption(
        f"Баланс: {st.session_state.score} очков · "
        f"Общий автоклик: {st.session_state.autoclicker}/сек"
    )

    for gift_key, gift_info in GIFTS.items():
            with st.container(border=True):
                c_info, c_action = st.columns([3, 1.4], vertical_alignment="center")
                with c_info: 
                    st.markdown(
                        f"{gift_info['icon']} **{gift_info['name']}** · Куплено: **{gift_info['count']}**"
                    )
                    st.write(f"{gift_info['decs']}")
                    st.caption(
                        f"Доход: {gift_info['income']}/сек за каждого "  
                        f"(сейчас дают: +{gift_info['income'] * gift_info['count']} /сек)" 
                    )

                with c_action: 
                    if st.button(
                        f'Купить {gift_info["cost"]}',  
                        key=f"buy_gift_{gift_key}",
                        use_container_width=True
                    ):
                        if st.session_state.score >= gift_info['cost']:
                            st.session_state.score -= gift_info['cost']
                            gift_info['count'] += 1
                            gift_info['cost'] = int(gift_info['cost'] * 2)
                            st.session_state.autoclicker += gift_info['income']
                            st.rerun()
                        else:
                            st.toast("Не хватает очков на питомца!")


