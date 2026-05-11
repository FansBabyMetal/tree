import streamlit as st
from graphviz import Digraph

# =========================
# NODE BST
# =========================
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# =========================
# INSERT BST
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
# TRAVERSAL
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
# DELETE SUBTREE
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
# GRAPHVIZ TREE
# =========================
def build_graph(tree, graph=None):

    if graph is None:
        graph = Digraph()
        graph.attr("node", shape="circle")

    if tree is not None:

        graph.node(str(tree.data))

        if tree.left:
            graph.edge(str(tree.data), str(tree.left.data))
            build_graph(tree.left, graph)

        if tree.right:
            graph.edge(str(tree.data), str(tree.right.data))
            build_graph(tree.right, graph)

    return graph


# =========================
# STREAMLIT
# =========================
st.set_page_config(
    page_title="BST Visualizer",
    page_icon="🌳",
    layout="centered"
)

st.title("🌳 Binary Search Tree Visualizer")

st.write("Visualisasi BST menggunakan Python + Streamlit + Graphviz")


# =========================
# SESSION STATE
# =========================
if "root" not in st.session_state:
    st.session_state.root = None


# =========================
# INPUT DATA
# =========================
st.subheader("Input Data")

input_data = st.text_input(
    "Masukkan angka dipisahkan koma",
    placeholder="Contoh: 50,30,70,20,40"
)

if st.button("Tambah Data"):

    if input_data:

        data_list = input_data.split(",")

        for item in data_list:

            try:
                value = int(item.strip())

                st.session_state.root = insert(
                    st.session_state.root,
                    value
                )

            except:
                st.error(f"Input salah: {item}")

        st.success("Data berhasil ditambahkan")


# =========================
# TAMPILKAN TREE
# =========================
if st.session_state.root:

    st.subheader("Visualisasi Tree")

    graph = build_graph(st.session_state.root)

    st.graphviz_chart(graph)

    # Traversal
    inorder_result = []
    preorder_result = []
    postorder_result = []

    inorder(st.session_state.root, inorder_result)
    preorder(st.session_state.root, preorder_result)
    postorder(st.session_state.root, postorder_result)

    st.subheader("Traversal")

    st.write("### Inorder")
    st.write(inorder_result)

    st.write("### Preorder")
    st.write(preorder_result)

    st.write("### Postorder")
    st.write(postorder_result)

    st.write(f"### Root / Head : {st.session_state.root.data}")


# =========================
# HAPUS DATA
# =========================
st.subheader("Hapus Subtree")

hapus = st.number_input(
    "Masukkan nilai yang ingin dihapus",
    step=1
)

if st.button("Hapus Data"):

    st.session_state.root = delete_subtree(
        st.session_state.root,
        int(hapus)
    )

    st.success("Subtree berhasil dihapus")


# =========================
# RESET TREE
# =========================
if st.button("Reset Tree"):

    st.session_state.root = None

    st.success("Tree berhasil direset")