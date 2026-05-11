import streamlit as st

# =========================
# Struktur Node BST
# =========================
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# =========================
# Insert Data
# =========================
def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)

    return root


# =========================
# Traversal
# =========================
def inorder(root, result):
    if root:
        inorder(root.left, result)
        result.append(root.data)
        inorder(root.right, result)


def preorder(root, result):
    if root:
        result.append(root.data)
        preorder(root.left, result)
        preorder(root.right, result)


def postorder(root, result):
    if root:
        postorder(root.left, result)
        postorder(root.right, result)
        result.append(root.data)


# =========================
# Hapus Subtree
# =========================
def delete_subtree(root, value):
    if root is None:
        return None

    if value < root.data:
        root.left = delete_subtree(root.left, value)

    elif value > root.data:
        root.right = delete_subtree(root.right, value)

    else:
        return None

    return root


# =========================
# Menampilkan Pohon
# =========================
def display_tree(node, level=0, prefix="Root: "):
    result = ""

    if node is not None:

        result += "    " * level + prefix + str(node.data) + "\n"

        if node.left:
            result += display_tree(node.left, level + 1, "L--- ")

        if node.right:
            result += display_tree(node.right, level + 1, "R--- ")

    return result


# =========================
# Streamlit UI
# =========================
st.set_page_config(
    page_title="BST Visualizer",
    page_icon="🌳",
    layout="centered"
)

st.title("🌳 Binary Search Tree (BST) Visualizer")
st.write("Implementasi BST menggunakan Python dan Streamlit")


# =========================
# Session State
# =========================
if "root" not in st.session_state:
    st.session_state.root = None


# =========================
# Input Data
# =========================
st.subheader("Input Data BST")

input_data = st.text_input(
    "Masukkan beberapa angka (pisahkan dengan koma)",
    placeholder="Contoh: 20,23,34,245,4567,1"
)

if st.button("Tambah Data"):

    if input_data:

        numbers = input_data.split(",")

        for num in numbers:

            try:
                value = int(num.strip())
                st.session_state.root = insert(
                    st.session_state.root,
                    value
                )

            except:
                st.error(f"Input tidak valid: {num}")

        st.success("Data berhasil ditambahkan!")


# =========================
# Tampilkan Tree
# =========================
if st.session_state.root:

    st.subheader("Visualisasi Pohon BST")

    tree_output = display_tree(st.session_state.root)

    st.code(tree_output, language="text")


    # Traversal
    in_result = []
    pre_result = []
    post_result = []

    inorder(st.session_state.root, in_result)
    preorder(st.session_state.root, pre_result)
    postorder(st.session_state.root, post_result)

    st.subheader("Traversal")

    st.write(f"**Inorder:** {in_result}")
    st.write(f"**Preorder:** {pre_result}")
    st.write(f"**Postorder:** {post_result}")

    st.write(f"**Root/Head:** {st.session_state.root.data}")


# =========================
# Hapus Node
# =========================
st.subheader("Hapus Subtree")

hapus_nilai = st.number_input(
    "Masukkan nilai yang ingin dihapus",
    step=1
)

if st.button("Hapus Data"):

    st.session_state.root = delete_subtree(
        st.session_state.root,
        int(hapus_nilai)
    )

    st.success("Subtree berhasil dihapus")


# =========================
# Reset Tree
# =========================
if st.button("Reset Tree"):

    st.session_state.root = None

    st.success("Tree berhasil direset")