
import pyxel

from jogo.armazenamento.armazenamento_progresso import ArmazenamentoProgresso, Progresso
from jogo.audio.efeitos_sonoros import EfeitosSonoros
from jogo.cenas.cena_fase import CenaFase
from jogo.cenas.cena_menu import CenaMenu
from jogo.cenas.cena_transicao import CenaTransicao
from jogo.cenas.cena_vitoria import CenaVitoria
from jogo.configuracoes import ALTURA, ARQUIVO_PROGRESSO, FPS, LARGURA, TITULO, TOTAL_FASES
from jogo.modelos.dados_fases import FASES


class App:

    def __init__(self):
        pyxel.init(LARGURA, ALTURA, title=TITULO, fps=FPS, quit_key=pyxel.KEY_NONE)
        pyxel.mouse(True)

        self.sons = EfeitosSonoros()
        self.sons.preparar()

        self.armazenamento = ArmazenamentoProgresso(ARQUIVO_PROGRESSO)
        self.progresso = self.armazenamento.carregar()

        self.cena = None
        self.trocar_cena(CenaMenu(self))

        pyxel.run(self.atualizar, self.desenhar)

    # Troca a tela atual
    def trocar_cena(self, cena):
        self.cena = cena
        self.cena.ao_entrar()

    # Atualiza a tela
    def atualizar(self):
        self.cena.atualizar()

    # Desenha a tela
    def desenhar(self):
        pyxel.cls(1)
        self.cena.desenhar()

    # Volta para o menu
    def ir_para_menu(self):
        self.armazenamento.salvar(self.progresso)
        self.trocar_cena(CenaMenu(self))

    # Começa um jogo novo
    def novo_jogo(self):
        self.progresso = Progresso()
        self.armazenamento.salvar(self.progresso)
        self.iniciar_fase(1)

    # Continua de onde o jogador parou
    def continuar_jogo(self):
        self.iniciar_fase(self.progresso.fase_liberada)

    # Abre uma fase
    def iniciar_fase(self, numero):
        self.trocar_cena(CenaFase(self, numero))

    # Quando uma fase termina
    def concluir_fase(self, numero, pintura):

        if numero >= TOTAL_FASES:
            self.progresso.concluido = True
            self.armazenamento.salvar(self.progresso)
            self.trocar_cena(CenaVitoria(self))
            return

        self.progresso.fase_liberada = max(
            self.progresso.fase_liberada,
            numero + 1
        )

        self.armazenamento.salvar(self.progresso)

        self.trocar_cena(
            CenaTransicao(self, FASES[numero - 1], pintura, FASES[numero])
        )
