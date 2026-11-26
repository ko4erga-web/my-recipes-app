import streamlit as st
import pandas as pd

st.set_page_config(page_title="Рецепты и КБЖУ", page_icon="🍲")
st.title("🍲 Рецепты и КБЖУ")

if "products" not in st.session_state:
    st.session_state.products = {
        "Куриная грудка": {"Ккал": 165, "Белки": 31, "Жиры": 3.6, "Углеводы": 0},
        "Рис сухой": {"Ккал": 360, "Белки": 7, "Жиры": 0.7, "Углеводы": 80},
        "Яйцо": {"Ккал": 143, "Белки": 13, "Жиры": 10, "Углеводы": 1.1},
        "Помидор": {"Ккал": 18, "Белки": 0.9, "Жиры": 0.2, "Углеводы": 3.9},
        "Огурец": {"Ккал": 15, "Белки": 0.7, "Жиры": 0.1, "Углеводы": 3.6},
        "Сыр": {"Ккал": 350, "Белки": 25, "Жиры": 27, "Углеводы": 2},
        "Оливковое масло": {"Ккал": 884, "Белки": 0, "Жиры": 100, "Углеводы": 0},
    }

st.subheader("Продукты: значения на 100 г")

products_table = pd.DataFrame.from_dict(
    st.session_state.products, orient="index"
).rename_axis("Продукт")
st.dataframe(products_table, use_container_width=True)

with st.expander("Добавить продукт"):
    with st.form("add_product"):
        product_name = st.text_input("Название продукта")
        col1, col2 = st.columns(2)
        calories = col1.number_input("Ккал на 100 г", min_value=0.0, step=1.0)
        protein = col2.number_input("Белки на 100 г", min_value=0.0, step=0.1)
        fat = col1.number_input("Жиры на 100 г", min_value=0.0, step=0.1)
        carbs = col2.number_input("Углеводы на 100 г", min_value=0.0, step=0.1)
        submitted = st.form_submit_button("Сохранить продукт")

        if submitted:
            if product_name.strip():
                st.session_state.products[product_name.strip()] = {
                    "Ккал": calories,
                    "Белки": protein,
                    "Жиры": fat,
                    "Углеводы": carbs,
                }
                st.success(f"Добавлен продукт: {product_name}")
                st.rerun()
            else:
                st.warning("Введи название продукта.")

st.subheader("Рассчитать рецепт")

recipe_name = st.text_input("Название рецепта", "Мой рецепт")
portions = st.number_input("Количество порций", min_value=1, value=2, step=1)
selected_products = st.multiselect(
    "Выбери продукты",
    options=list(st.session_state.products.keys())
)

if selected_products:
    st.write("Укажи вес каждого продукта в граммах:")
    amounts = {}

    for product in selected_products:
        amounts[product] = st.number_input(
            f"{product}, г",
            min_value=0.0,
            value=100.0,
            step=10.0,
            key=f"amount_{product}",
        )

    total = {"Ккал": 0.0, "Белки": 0.0, "Жиры": 0.0, "Углеводы": 0.0}

    for product, grams in amounts.items():
        nutrition = st.session_state.products[product]
        for nutrient in total:
            total[nutrient] += nutrition[nutrient] * grams / 100

    per_portion = {key: value / portions for key, value in total.items()}

    st.subheader(f"Результат: {recipe_name}")
    col1, col2 = st.columns(2)

    with col1:
        st.write("**Во всём рецепте:**")
        st.write(f"Ккал: {total['Ккал']:.1f}")
        st.write(f"Белки: {total['Белки']:.1f} г")
        st.write(f"Жиры: {total['Жиры']:.1f} г")
        st.write(f"Углеводы: {total['Углеводы']:.1f} г")

    with col2:
        st.write("**На одну порцию:**")
        st.write(f"Ккал: {per_portion['Ккал']:.1f}")
        st.write(f"Белки: {per_portion['Белки']:.1f} г")
        st.write(f"Жиры: {per_portion['Жиры']:.1f} г")
        st.write(f"Углеводы: {per_portion['Углеводы']:.1f} г")

    st.subheader("Ингредиенты")
    ingredients_table = pd.DataFrame(
        [{"Продукт": product, "Вес, г": grams} for product, grams in amounts.items()]
    )
    st.dataframe(ingredients_table, use_container_width=True)

    recipe_photo = st.file_uploader(
        "При желании добавь фото блюда",
        type=["png", "jpg", "jpeg"]
    )
    if recipe_photo:
        st.image(recipe_photo, caption=recipe_name, use_container_width=True)
else:
    st.info("Выбери хотя бы один продукт, чтобы рассчитать рецепт.")