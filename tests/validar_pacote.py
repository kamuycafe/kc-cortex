#!/usr/bin/env python3
"""Verificação local do pacote, sem conexão, IA ou alteração de dados reais."""
from pathlib import Path
import re
import shutil
import struct
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PROMPT = ROOT / "KC_Cortex_3.0.txt"
TEMPLATES = ROOT / "templates"


class TesteDistribuicao(unittest.TestCase):
    def test_documentacao_e_modelos(self):
        texto = PROMPT.read_text(encoding="utf-8")
        blocos = dict(re.findall(r"^--- (.+?\.txt) ---\n(.*?)^--- fim ---\s*$", texto, re.M | re.S))
        self.assertEqual(set(blocos), {
            "Mapa_do_Sistema.txt", "Manual_de_Organizacao.txt",
            "Indice_do_Projeto.txt", "Manual_Tecnico.txt"
        })
        for arquivo, conteudo in blocos.items():
            self.assertEqual((TEMPLATES / arquivo).read_text(encoding="utf-8"), conteudo.rstrip() + "\n")
        vinculo = re.search(r"^---\n(Meu sistema de memória operacional.*?)\n---$", texto, re.M | re.S)
        self.assertIsNotNone(vinculo)
        self.assertEqual((TEMPLATES / "Vinculo_Persistente.txt").read_text(encoding="utf-8").strip(), vinculo.group(1))
        self.assertTrue((ROOT / "LICENSE").read_text(encoding="utf-8").strip() in texto)
        for pasta in (ROOT, ROOT / "docs", ROOT / "tests", ROOT / "assets"):
            for md in pasta.glob("*.md"):
                for destino in re.findall(r"\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
                    if destino.startswith(("https://", "http://", "#")):
                        continue
                    self.assertTrue((md.parent / destino.split("#")[0]).exists(), f"{md.name}: {destino}")

    def test_identidade_visual(self):
        svg = ET.parse(ROOT / "assets/KC-Cortex.svg").getroot()
        self.assertEqual(svg.attrib["viewBox"], "0 0 120 120")
        self.assertIn("#6943A8", (ROOT / "assets/KC-Cortex.svg").read_text())
        png = (ROOT / "assets/KC-Cortex.png").read_bytes()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", png[16:24]), (1024, 1024))
        self.assertEqual(png[25], 6)  # PNG RGBA
        ico = (ROOT / "assets/KC-Cortex.ico").read_bytes()
        zero, tipo, n = struct.unpack_from("<HHH", ico)
        self.assertEqual((zero, tipo), (0, 1))
        tamanhos = {tuple(v or 256 for v in ico[6+i*16:8+i*16]) for i in range(n)}
        self.assertTrue({(16, 16), (32, 32), (48, 48), (256, 256)} <= tamanhos)

    def test_sem_links_de_conta_ou_segredos(self):
        for f in ROOT.rglob("*"):
            if not f.is_file() or f.suffix.lower() not in {".txt", ".md", ".py", ".svg"}:
                continue
            # Padrões de links de usuários e segredos. O método não contém dados privados.
            s = f.read_text(encoding="utf-8")
            self.assertFalse(re.search(r"https?://drive\.google\.com/(?:file/d|drive/folders)/[A-Za-z0-9_-]{20,}", s))
            self.assertFalse(re.search(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----", s))
            self.assertFalse(re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", s))


class TesteEstruturaFicticia(unittest.TestCase):
    def test_fluxo_local_controlado(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp) / "Biblioteca de Teste"
            memoria, galeria = raiz / "Memória", raiz / "Galeria"
            nome_projeto = "Farol de Papel"
            projeto, ref = memoria / nome_projeto, galeria / nome_projeto
            for p in (projeto, ref):
                for s in ("Histórico", "Materiais"):
                    (p / s).mkdir(parents=True)
            mapa = raiz / "Mapa_do_Sistema.txt"
            manual = raiz / "Manual_de_Organizacao.txt"
            # Mapa de exemplo com caminhos reais da instalação temporária; sem IDs inventados.
            dirs = sorted(str(d.relative_to(memoria)) for d in memoria.rglob("*") if d.is_dir())
            mapa.write_text("Biblioteca de Teste — MAPA DO SISTEMA\n" +
                            "Raiz: " + str(raiz) + "\n" +
                            "\n".join(f"{d} | Memória/{d} | Galeria/{d}" for d in dirs),
                            encoding="utf-8")
            manual.write_text("Biblioteca de Teste\nEspelhar pastas. Atualizar mapa. Preservar histórico.\n", encoding="utf-8")
            self.assertTrue(all(d in mapa.read_text(encoding="utf-8") for d in dirs))
            self.assertEqual(dirs, sorted(str(d.relative_to(galeria)) for d in galeria.rglob("*") if d.is_dir()))
            self.assertIn("Espelhar", manual.read_text(encoding="utf-8"))
            atual = projeto / "Farol_ATUAL.txt"
            rascunho = projeto / "Farol_v02.txt"
            referencia = ref / "Referencia_Farol.txt"
            atual.write_text("Aprovado: 18 cm\n", encoding="utf-8")
            rascunho.write_text("Hipótese: 22 cm (não aprovada)\n", encoding="utf-8")
            referencia.write_text("Referência fictícia: cobertura branca\n", encoding="utf-8")
            indice = projeto / "Indice_do_Projeto.txt"
            indice.write_text("Oficial: Farol_ATUAL.txt\nDecisão: 18 cm\nPendência: escolher o papel da cobertura.\nReferência: Galeria/Farol de Papel/Referencia_Farol.txt\n", encoding="utf-8")
            # Recuperação determinística pelo índice, sem inferir pela data mais recente.
            recuperado = indice.read_text(encoding="utf-8")
            nome = re.search(r"^Oficial: (.+)$", recuperado, re.M).group(1)
            self.assertIn("18 cm", (projeto / nome).read_text(encoding="utf-8"))
            self.assertIn("escolher o papel", recuperado)
            self.assertIn("não aprovada", rascunho.read_text(encoding="utf-8"))
            self.assertFalse((ref / atual.name).exists())
            self.assertTrue(referencia.exists())
            # Escrita reversível e preservação de uma versão substituída de teste.
            registro = projeto / "Registro_de_Teste.txt"
            registro.write_text("Teste inicial", encoding="utf-8")
            historico = projeto / "Histórico/Registro_de_Teste_v1.0.txt"
            shutil.copyfile(registro, historico)
            registro.write_text("Teste alterado", encoding="utf-8")
            self.assertEqual(registro.read_text(encoding="utf-8"), "Teste alterado")
            self.assertEqual(historico.read_text(encoding="utf-8"), "Teste inicial")
            self.assertFalse((projeto / "Arquivo_Inexistente.txt").exists())
            copia = Path(tmp) / "copia_de_teste"
            shutil.copytree(raiz, copia)
            self.assertEqual((copia / registro.relative_to(raiz)).read_bytes(), registro.read_bytes())


if __name__ == "__main__":
    unittest.main(verbosity=2)
