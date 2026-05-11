import streamlit as st
from graphviz import Digraph

# =====================================
# CLASS NODE BST
# =====================================
class Node:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.left = None
        self.right = None


# =====================================
# INSERT BST
# =====================================
def insert(root, nim, nama):

    if root is None:
        return Node(nim, nama)

    if nim < root.nim:
        root.left = insert(root.left, nim, nama)

    elif nim > root.nim:
        root.right = insert(root.right, nim, nama)

    return root


# =====================================
# INORDER
# =====================================
def inorder(root, result):

    if root:

        inorder(root.left, result)

        result.append({
            "NIM": root.nim,
            "Nama": root.nama
        })

        inorder(root.right, result)


# =====================================
# SEARCH
# =====================================
def search(root, nim):

    if root is None:
        return None

    if nim == root.nim:
        return root

    elif nim < root.nim:
        return search(root.left, nim)

    else:
        return search(root.right, nim)


# =====================================
# DELETE SUBTREE
# =====================================
def delete_subtree(root, nim):

    if root is None:
        return None

    if nim < root.nim:
        root.left = delete_subtree(root.left, nim)

    elif nim > root.nim:
        root.right = delete_subtree(root.right, nim)

    else:
        return None

    return root


# =====================================
# VISUALISASI TREE
# =====================================
def build_graph(tree, graph=None):

    if graph is None:
        graph = Digraph()
        graph.attr("node", shape="circle")

    if tree:

        label = f"{tree.nama}\n{tree.nim}"

        graph.node(str(tree.nim), label)

        if tree.left:
            graph.edge(str(tree.nim), str(tree.left.nim))
            build_graph(tree.left, graph)

        if tree.right:
            graph.edge(str(tree.nim), str(tree.right.nim))
            build_graph(tree.right, graph)

    return graph


# =====================================
# DEKODE NIM
# =====================================
def decode_nim(nim):

    nim = str(nim)

    fakultas = nim[0:2]
    jurusan = nim[2:5]
    jalur = nim[5:7]
    angkatan = nim[7:9]
    lulus = nim[9:11]
    unik = nim[11:14]

    jalur_map = {
        "18": "SNBP",
        "28": "SNBT",
        "38": "MANDIRI"
    }

    return {
        "Fakultas": fakultas,
        "Jurusan": jurusan,
        "Jalur Masuk": jalur_map.get(jalur, "Tidak diketahui"),
        "Angkatan": f"20{angkatan}",
        "Perkiraan Lulus": f"20{lulus}",
        "Kode Unik": unik
    }


# =====================================
# STREAMLIT
# =====================================
st.set_page_config(
    page_title="BST Mahasiswa",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Binary Search Tree Data Mahasiswa")

st.write("""
Aplikasi BST untuk pencarian dan visualisasi data mahasiswa berdasarkan NIM.
""")


# =====================================
# SESSION STATE
# =====================================
if "root" not in st.session_state:
    st.session_state.root = None


# =====================================
# INPUT DATA MAHASISWA
# =====================================
st.header("➕ Tambah Mahasiswa")

col1, col2 = st.columns(2)

with col1:
    nim = st.text_input(
        "Input NIM",
        placeholder="08011182328001"
    )

with col2:
    nama = st.text_input(
        "Input Nama Mahasiswa"
    )

if st.button("Tambah Mahasiswa"):

    if nim and nama:

        try:

            nim_int = int(nim)

            st.session_state.root = insert(
                st.session_state.root,
                nim_int,
                nama
            )

            st.success("Mahasiswa berhasil ditambahkan")

        except:
            st.error("NIM harus berupa angka")


# =====================================
# VISUALISASI TREE
# =====================================
if st.session_state.root:

    st.header("🌳 Visualisasi BST")

    graph = build_graph(st.session_state.root)

    st.graphviz_chart(graph)


# =====================================
# TAMPILKAN DATA
# =====================================
if st.session_state.root:

    st.header("📋 Data Mahasiswa")

    hasil = []

    inorder(st.session_state.root, hasil)

    st.dataframe(hasil, use_container_width=True)


# =====================================
# SEARCH MAHASISWA
# =====================================
st.header("🔍 Cari Mahasiswa")

cari_nim = st.text_input(
    "Masukkan NIM yang dicari"
)

if st.button("Cari"):

    if cari_nim:

        try:

            hasil = search(
                st.session_state.root,
                int(cari_nim)
            )

            if hasil:

                st.success("Mahasiswa ditemukan")

                st.write(f"### Nama : {hasil.nama}")
                st.write(f"### NIM : {hasil.nim}")

                info = decode_nim(hasil.nim)

                st.subheader("Informasi NIM")

                st.write(f"Fakultas : {info['Fakultas']}")
                st.write(f"Jurusan : {info['Jurusan']}")
                st.write(f"Jalur Masuk : {info['Jalur Masuk']}")
                st.write(f"Angkatan : {info['Angkatan']}")
                st.write(f"Perkiraan Lulus : {info['Perkiraan Lulus']}")
                st.write(f"Kode Unik : {info['Kode Unik']}")

            else:
                st.error("Mahasiswa tidak ditemukan")

        except:
            st.error("NIM tidak valid")


# =====================================
# HAPUS DATA
# =====================================
st.header("❌ Hapus Subtree")

hapus_nim = st.text_input(
    "Masukkan NIM yang ingin dihapus"
)

if st.button("Hapus"):

    if hapus_nim:

        try:

            st.session_state.root = delete_subtree(
                st.session_state.root,
                int(hapus_nim)
            )

            st.success("Subtree berhasil dihapus")

        except:
            st.error("Input tidak valid")


# =====================================
# RESET
# =====================================
st.header("🔄 Reset")

if st.button("Reset Semua Data"):

    st.session_state.root = None

    st.success("Semua data berhasil dihapus")