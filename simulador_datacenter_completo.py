#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simulador de Perguntas sobre Data Center - Streamlit
Versão Completa com todas as perguntas do arquivo anexo
"""

import streamlit as st
import pandas as pd
import re
import random
from datetime import datetime, timedelta
import time

# Configuração da página
st.set_page_config(
    page_title="Simulador Data Center - CDCP Completo",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado para melhorar a aparência
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    .question-container {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #007bff;
        margin: 1rem 0;
    }
    .option-button {
        width: 100%;
        margin: 0.25rem 0;
        padding: 0.75rem;
        text-align: left;
        background-color: white;
        border: 2px solid #dee2e6;
        border-radius: 5px;
        cursor: pointer;
    }
    .correct-answer {
        background-color: #d4edda !important;
        border-color: #28a745 !important;
    }
    .wrong-answer {
        background-color: #f8d7da !important;
        border-color: #dc3545 !important;
    }
    .timer {
        font-size: 1.2rem;
        font-weight: bold;
        color: #dc3545;
    }
    .score-card {
        background-color: #e7f3ff;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #007bff;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def extract_all_questions():
    """Extrai todas as perguntas do arquivo anexo e retorna um DataFrame"""
    
    # Texto completo com todas as perguntas do arquivo anexo
    raw_text = """
O tempo de inatividade não planejado de um Data Center tem impacto nos resultados dos negócios?
A. Não, porque os Data Centers operam independentemente do negócio
B. Não, o tempo de inatividade não planejado do Data Center já está planejado financeiramente no processo anual de planejamento orçamentário
C. Sim, o tempo de inatividade do Data Center pode resultar em tempo de inatividade dos negócios
D. Sim, mas o tempo de inatividade do Data Center só afeta a indústria aérea

Qual fórmula pode fornecer um simples "custo de inatividade por hora" sem levar em conta a sazonalidade e outros fatores?
A. Receita/52
B. Receita/1024
C. Receita/365
D. Receita/8760

Qual é um problema comum para os Data Centers de hoje?
A. Eles não retratam uma imagem profissional para os visitantes
B. Eles não estão, em geral, prontos para a implantação da tecnologia do amanhã
C. Eles são muito frios para o pessoal trabalhar em uma base 24 x 7
D. Eles estão localizados muito longe, fora do centro da cidade

Quais são as duas principais causas de inatividade em um Data Center?
A. Erros humanos e falhas de Equipamentos/Sistemas
B. Mau funcionamento de Software e falhas em Equipamentos e Sistemas
C. Desastre no site e vírus de computador
D. Desastre no local e erro humano

Os Campos Eletromagnéticos (EMF) podem causar falhas no Data Center?
A. Sim, altos níveis de EMF podem causar falhas no Data Center
B. Não, apenas problemas de energia causarão falhas no Data Center
C. Não, apenas problemas de refrigeração causarão falhas no Data Center
D. Sim, mas só o EMF causado por raios

Qual dos seguintes é um exemplo de uma Norma de instalação de Data Center?
A. Uptime Institute topologia Tier
B. ANSI/TIA-942
C. PCI-DSS
D. ISO 14000

A partir do qual a classificação torna-se relevante a exigência de manutenção simultânea (concorrente)?
A. Rated-4
B. Rated-3
C. Rated-2
D. Rated-1

Qual declaração reflete melhor a exigência legal para que as normas sejam usadas na construção de Data Centers?
A. Normas internacionais sobrepõem as normas locais
B. As normas não importam, desde que o Data Center esteja apto para o seu propósito
C. Use sempre a Norma mais fácil de implementar
D. Normas locais sobrepõem as normas internacionais

Projeto de classificação de Data Center que dá o mais alto nível de disponibilidade esperada?
A. Rated-1
B. Rated-2
C. Rated-3
D. Rated-4

Eu preciso verificar as normas locais se já estou em conformidade com as normas internacionais?
A. As normas locais não devem ser verificadas, pois alguns países têm muitas normas locais, o que atrasará a construção do Data Center
B. Você precisa verificar as normas locais para garantir o cumprimento destas normas
C. A conformidade apenas com as normas internacionais é boa o suficiente, pois a maioria das normas locais são derivadas de normas internacionais
D. Os Data Centers só precisam cumprir as normas internacionais, uma vez que estão conectados a uma infraestrutura de rede internacional

Qual das normas abaixo tem um esquema oficial de acreditação?
A. Uptime Institute Tier
B. ANSI/TIA-942
C. BICSI-002
D. EN-50600

A seleção adequada do site e o design do Data Center levam em conta principalmente:
A. O número de funcionários que serão alocados para futuras operações de Data Center
B. Necessidades atuais e requisitos futuros (planejados) de crescimento do negócio
C. Só as necessidades atuais, já que ninguém pode prever o futuro
D. A possibilidade de ter espaço suficiente para escritórios no prédio

Antes de fazer a seleção de um site de Data Center, é preciso:
A. Certificar-se de que o Data Center não está muito longe do escritório principal
B. Realizar uma extensa análise de risco sobre potenciais perigos naturais e causados pelo homem
C. Certificar-se de há estacionamento suficiente tanto para funcionários quanto para visitantes
D. Que o prédio tenha uma cafeteria própria

A desembalagem de novos equipamentos ocorrerá no(a):
A. Meet-Me Room / Sala das Operadoras
B. Data Hall / Sala de Computadores/Servidores
C. Holding Area / Área de Recebimento/Doca
D. Staging Area / Área de Testes

Qual é o propósito de um corredor de serviço?
A. Criar um ambiente seguro e condicionado onde a mídia pode ser armazenada de forma controlada
B. É um nome genérico para caminhos que levam a outras salas que contêm equipamentos como Sala de Bateria, Sala de Gerador etc.
C. Fornecer uma área onde computadores podem ser atendidos e montados
D. Fornecer uma área de trabalho para operadores de computadores

As conexões de telecomunicações e os pontos de entrega das operadoras ocorrem:
A. No Meet-Me Room / Sala das Operadoras
B. No Centro de Controle de Operações de Rede (NOC)
C. Na Sala de Segurança
D. No Corredor de Serviços

Um novo servidor está chegando ao seu Data Center, onde deve ser testado?
A. Na área de Recebimento/Doca
B. Na sala de computadores
C. Na área de armazenamento
D. Na área de testes

Qual é a melhor prática para cortar buracos na placa de piso elevado?
A. Em qualquer lugar, pois as placas são projetadas para permitir recortes em qualquer ponto
B. Desenhe uma cruz na placa e, ao fazer um recorte, não toque em nenhuma linha e evite os cantos
C. Desenhe uma linha no meio da placa e nunca toque na linha ao fazer o corte
D. Corte as placas nos cantos para que os pedestais possam ser usados como gerenciadores de cabos

Por que deve haver uma folga entre a unidade de Ar Condicionado e a estrutura do piso elevado?
A. Para garantir que a sobrepressão possa ser liberada do piso elevado
B. Para permitir fácil acesso à manutenção
C. Para garantir que a vibração não seja transferida para o piso elevado
D. Para permitir passagem de bandejas de cabos

Qual é o espaço mínimo absoluto exigido entre a laje e o piso elevado quando usado para distribuição de ar frio?
A. 40 cm
B. 60 cm
C. 80 cm
D. 100 cm

Qual é o tipo mais prejudicial de carga do piso?
A. Carga Concentrada / Pontual (CL/PL)
B. Carga Distribuída Uniformemente (UDL)
C. Carga Rolante (RL)
D. Todas as cargas são igualmente prejudiciais

Os Forros possuem muitas funções, incluindo:
A. Garantir estanqueidade para manter a concentração adequada de gás supressor de fogo
B. Distribuir luminárias para maximizar a taxa de Lux
C. Fornecer rota alternativa para remoção de pó
D. Ocultar luminárias, tubulação de supressão, dutos, melhorar estética e servir como retorno do ar

Qual é o espaço livre mínimo necessário abaixo dos Sprinklers (água) e bicos de supressão à base de gás?
A. 46 cm / 18"
B. 64 cm / 25"
C. 60 cm / 24"
D. 120 cm / 47"

O fio de cobre usado para aterrar os racks para o SRG deve ser de que tipo?
A. Cabo de cobre fino
B. Cabo de cobre grosso
C. Fio de cobre trançado (cordoalha) ou tira de cobre plana
D. Cabo de cobre com isolamento plástico

Qual é a unidade de medida mais recomendada de intensidade da iluminação em Data Centers?
A. Lux
B. Watt/m2 ou Watt/pé2
C. Watt
D. Lúmen

Onde as luminárias devem estar localizadas na sala de computadores?
A. No corredor quente
B. No corredor frio
C. Em todos os corredores
D. Só nas saídas de emergência

Qual é o valor mínimo necessário para a intensidade de iluminação da sala de computadores?
A. 200 Lúmens
B. 300 Lux
C. 500 Lux
D. 600 Lúmens

O que deve ser considerado ao usar iluminação fluorescente no Data Center?
A. Não conectar ao grupo gerador
B. Instalar apenas em áreas de suporte
C. Não conectar à concessionária
D. Não conectar ao mesmo UPS que suporta o TI

Qual é o propósito da iluminação de emergência?
A. Permitir continuidade das atividades
B. Notificar falha de energia
C. Permitir fuga segura durante falha/desligamento
D. Servir como alarme para evacuação

Qual é o principal problema quando as luzes de emergência são colocadas só no teto?
A. Podem não iluminar adequadamente devido à fumaça
B. Manutenção difícil
C. Vazamento de água difícil de detectar
D. Não é permitido por norma

Comparado com luzes de emergência autônomas, qual a vantagem de uma EPS?
A. Não há vantagem
B. Pode ser usada para luzes de emergência e computadores
C. Não requer baterias
D. Proporciona manutenção fácil e centralizada

A iluminação apropriada ajuda a:
A. Melhorar atenção, evitar fadiga, reconhecer perigos
B. Trabalhar mais facilmente com cabos coloridos sob o piso
C. Melhorar segurança (crachás mais visíveis)
D. Reduzir custos pelo calor do sistema de iluminação

Qual é a principal diferença entre uma ATS e uma STS?
A. STS tem tempo de comutação muito rápido (<20 ms)
B. STS tem tempo de comutação lento (>50 ms)
C. STS é make-before-break e ATS é break-before-make
D. STS é para alta tensão e ATS para baixa

Quando tiver duas fontes de energia não sincronizadas, a ATS/STS precisa ser do tipo:
A. Break-before-make (abrir antes de fechar)
B. Make-before-break (fechar antes de abrir)
C. Ambos podem ser usados
D. Nunca podem lidar com fontes não sincronizadas

Quais são os requisitos para o balanceamento de fases em alimentação trifásica?
A. Sem requisitos
B. Preferencialmente 10–15 %
C. Preferencialmente 25–35 %
D. Só necessário para monofásicos

Qual é a principal vantagem do Barramento de Distribuição (BBT) vs. cabeamento padrão?
A. Mais barato
B. Potência fixa
C. Permite flexibilidade
D. Pode ser colocado em cima ou sob o piso

Qual o nível da resistência de aterramento "limpo" para o Data Center?
A. <1% da tensão de linha/fase para o neutro
B. >1 Ohm
C. =1 Ohm
D. <1 Ohm

Quais objetos na sala do computador devem ser ligados ao terra?
A. Racks e piso elevado (SRG)
B. Racks e bandejas de cabos metálicos
C. Racks, bandejas de cabos e Ar Condicionados
D. Todos os objetos metálicos

Qual é o nível recomendado do Ruído do Modo Comum (CMN)?
A. >10 V no nível do rack
B. >5 V no nível do rack
C. <1 V (máx. 3 V)
D. CMN não tem efeito

Qual é a maneira recomendada de reduzir o CMN?
A. Transformador isolador com ligação Terra–Neutro
B. UPS verdadeiramente online de dupla conversão
C. Instalar o UPS o mais longe possível do TI
D. Usar PDU's com Fator de Forma-4b Tipo-7

Qual é o local recomendado para o Transformador Isolador em relação ao TI?
A. O mais próximo possível do TI (considerando EMF)
B. O mais longe possível do TI
C. Sempre na chegada da energia (código elétrico)
D. Fora da sala de computadores, obrigatoriamente

O que o 'Fator de Forma' descreve para quadros de distribuição elétrica (DB)?
A. Dimensões físicas do DB
B. Estética (cor etc.)
C. Separação física de componentes funcionais e conexões
D. Como montar as partes do DB

Os graus de proteção IP consistem em dois números. O que descrevem e qual a melhor proteção?
A. 1º: sólidos; 2º: água; menor número = melhor
B. 1º: sólidos; 2º: água; maior número = melhor
C. 1º: água; 2º: sólidos; maior número = melhor
D. Não aplicável aos Data Centers

Qual é a principal causa de Distorção Harmônica Total da Tensão (THDv)?
A. Falta de manutenção adequada
B. Uso de equipamentos não-TI
C. Distorção Harmônica Total da Corrente (THDi)
D. UPS/estabilizadores com pouca regulação

Qual fórmula está correta?
A. Watt = Volt-Ampere / Fator de Potência
B. Watt = Volt-Ampere * Fator de Potência
C. Fator de Potência = Volt-Ampere * Watt
D. Volt-Ampere = Watt * Fator de Potência

Os geradores precisam ser testados?
A. Sim, free-running (mensal)
B. Não, não faz sentido
C. Não, pois há o UPS
D. Sim, free-running (mensal) e teste de carga (trimestral)

Qual a desvantagem de um UPS dinâmico?
A. Pesados e mais barulhentos
B. Precisa de gerador reserva (autonomia <60 s)
C. Requer resfriamento adicional (alta T reduz vida útil)
D. Só disponível para grande porte

Qual configuração paralela do UPS é a mais confiável?
A. By-pass / Hot-Standby paralelo
B. Paralelo Redundante
C. Paralelo Redundante Isolado
D. Configuração não influencia na confiabilidade

O fornecedor oferece UPS classe VFD. É adequado para missão crítica?
A. Sim
B. Não
C. Sim, se redundante
D. Sim, mas só com baterias externas

Qual a vantagem do Smart-mode/Eco-mode do UPS?
A. Reduz manutenção
B. É apenas marketing
C. Oferece economia de energia
D. Pode ser usado sem baterias

O que precisa ser instalado na sala ao usar baterias de íons de lítio?
A. Sistema de Gerenciamento de Baterias (BMS)
B. Ar condicionado extra
C. Ventilação para gás hidrogênio
D. Suprimento de água

O UPS tem testador interno de baterias, ainda precisa testar ao nível do monobloco?
A. Não, já tem testador
B. Não, o UPS envia alarme quando tensão baixa
C. Sim, UPS testa só ao nível do banco; monobloco dá status detalhado
D. Não é recomendável, não aumenta vida útil

Qual é o propósito do Escaneamento Termográfico (Termografia) no Data Center?
A. Detectar riscos potenciais na instalação elétrica
B. Detectar ineficiências de resfriamento no sistema de refrigeração
C. Detectar vazamentos de ar que reduzam concentração de gás de incêndio
D. Verificar temperatura corporal da equipe (vírus)

Os campos magnéticos do tipo 'H' ou 'B' são criados por?
A. Corrente elétrica (maior corrente, campo mais forte)
B. Fluxo magnético da Terra (varia por mês)
C. Tensão (maior tensão, campo mais forte)
D. Ruído de modo comum (CMN)

Qual campo pertence aos campos magnéticos e qual o nível de segurança comum para humanos?
A. Campo 'E' até 10 mG
B. Campo 'E' até 37,5 mG
C. Campo 'H' até 10 mG
D. Campo 'H' até 37,5 mG

O cabeamento de par trançado blindado protege contra EMF de cabos de alimentação?
A. Sim, mas só se o cabo de alimentação for em trifólio
B. Sim, a blindagem é projetada para EMF de baixa frequência
C. Não, a blindagem é para 'Alien Cross Talk' e pouco protege contra EMF de baixa frequência
D. Não, é para proteção física contra vandalismo

Qual é a maneira mais econômica de evitar problemas de EMF?
A. Distância entre fonte EMF e cabos de TI/rede
B. Blindagem aprovada pela TUV
C. Reduzir a tensão da sala
D. Reduzir a temperatura da sala para 18 ºC

Quando se refere ao espaço interno de montagem em racks, qual é a altura de 1 "U" ou "RU"?
A. 19" (60 cm)
B. 24" (80 cm)
C. 1,75" (4,445 cm)
D. 3,5" (8,59 cm)

O que determina a profundidade de um rack de computador?
A. Necessidade de fluxo de ar
B. Facilidade de manutenção
C. Espaço disponível
D. Tamanho do equipamento de TI a ser instalado

Ao lidar com racks de porta de vidro, o ar frio é injetado no rack:
A. Pela porta traseira (downflow)
B. Pela porta da frente (downflow)
C. Pela parte superior (ventiladores/aberturas)
D. Pela parte inferior do rack

O rack deve abrigar equipamentos com carga térmica de 12 kW. Qual tipo de rack?
A. Porta de vidro
B. Porta perfurada/gradeada
C. Porta de malha
D. Rack de dois postes

Qual é a cor preferida para os racks de equipamentos?
A. Preto
B. Branco
C. Verde
D. Vermelho

O que considerar ao ter rodízios/pés sob o rack?
A. Maiores para evitar carga pontual pesada
B. Saias para evitar mistura de ar quente/frio
C. Material macio (borracha) para não danificar o piso
D. Não usar em missão crítica

Além dos equipamentos de TI, qual é a maior carga de energia na infraestrutura do Data Center?
A. UPS
B. Equipamentos de refrigeração (HVAC)
C. Iluminação
D. PDU

Qual é a temperatura recomendada atualmente (ASHRAE TC 9.9) para TI?
A. 8–18 ºC
B. 20–40 ºC
C. 18–27 ºC
D. 25–45 ºC

Os valores de temperatura e umidade indicados no visor da unidade de Ar Condicionado são medidos em que ponto?
A. Valor médio entre entrada e exaustão
B. Valor medido na entrada de ar do AC
C. Valor medido no exaustor (saída)
D. Valor medido na frente do rack

Qual é o efeito de alta umidade relativa do ar no Data Center?
A. Risco de descarga eletrostática
B. Umidade não é importante, apenas temperatura
C. Risco de detectores de fumaça falharem
D. Risco de corrosão

Qual é a unidade de medida preferida para a capacidade de refrigeração?
A. Ton (TR)
B. Watt
C. BTU
D. Cavalo-vapor

Que tipo de calor o equipamento de TI gera?
A. Calor latente
B. Calor sensível
C. Calor latente e sensível
D. Calor radiante

Quais são os quatro principais componentes de um circuito de refrigeração?
A. Evaporação, filtro de membrana, sensor, válvula de pressão
B. Evaporador, compressor, condensador, válvula de expansão
C. Condensador, válvula de expansão, tanque tampão, unidade de degelo
D. Termostato, interface de monitoramento, unidade interna, externa

O que considerar ao usar um Air Handler Direto para um Data Center?
A. Custo de operação (energia) tende a ser maior
B. Temperatura, umidade e contaminação externas
C. Espaço interno necessário é grande
D. Disponibilidade de energia trifásica

Ao projetar com piso elevado, onde os equipamentos de Ar Condicionado devem ser colocados?
A. Perpendicular ao corredor quente
B. Perpendicular ao corredor frio
C. Perto da porta de entrada (cortina de ar)
D. Perpendicular ao lado do rack

Qual é o propósito de usar painéis cegos (Blanking Panels) nos racks?
A. Esconder adesivos de marca por segurança
B. Razões estéticas para visual uniforme
C. Evitar vazamento/curto-circuito de ar dentro do rack
D. Evitar gerenciamento inadequado de cabos

Qual é o potencial risco ao usar canalização de ar frio montada no piso?
A. Refrigeração dos racks vizinhos pode ser impactada
B. Não há riscos
C. Aumenta a umidade relativa
D. Aumenta a temperatura ambiente

Onde podemos implantar a refrigeração In-Row?
A. Apenas em ambiente sem piso elevado
B. Apenas em sala com forro
C. Pode ser usada com/sem piso elevado e como resfriamento suplementar
D. Apenas como resfriamento suplementar em piso elevado

O que considerar ao implementar confinamento de corredor quente/frio em sala existente?
A. Equipamento muito quente na traseira do rack
B. Delta-T aumenta muito
C. Potenciais problemas com supressão de incêndio existente
D. Mais difícil instalar cabos na área contida

De uma perspectiva de refrigeração, apenas uma pequena área precisa ser confinada. Qual solução é preferida?
A. Confinamento do corredor quente
B. Confinamento do corredor frio
C. Não há preferência
D. Cobrir toda a sala

Qual é o principal risco para um Data Center quando o fornecimento de água falha?
A. Falha de TI/negação de acesso
B. Falha nos sistemas de resfriamento DX
C. Problemas no resfriamento dos geradores
D. Mudanças bruscas na umidade relativa

Quais são os potenciais riscos ao usar água de poço como backup?
A. Pressão muito alta pode causar vazamentos
B. Baixa qualidade reduz eficiência/vida do Chiller e baixa capacidade de fornecimento
C. Corrosão nas bobinas evaporadoras dos ACs
D. Temperatura muito baixa cria corredor frio muito frio

Qual é a vantagem ao usar um lago de retenção como água de backup?
A. Requer grande área
B. Risco de contaminação
C. Quantidade fixa de água de backup
D. Temperatura pode variar

Quais são as vantagens/desvantagens do cabeamento estruturado?
A. Reduz risco de inatividade, mas complica descoberta de falhas
B. Permite reconexão mais fácil, mas requer crimpagem no local
C. Permite maior comprimento de cabo
D. Reduz o risco e facilita reconexão sempre

O que considerar ao usar cabos de manobra (Patch Cord)?
A. Patch Cord deve ser mesmo nível ou inferior ao cabeamento estruturado
B. Patch Cord deve ser mesmo nível ou superior ao cabeamento estruturado
C. Só pode ser usado com patch panels planos
D. Só pode ser usado com patch panels angulares

O cabo de fibra óptica vem com as especificações 50/125 µm. O que os números representam?
A. 1º = distância para 10 Gb/s; 2º = distância para 1 Gb/s
B. 1º = diâmetro do núcleo (core); 2º = diâmetro do revestimento (cladding)
C. 1º = diâmetro do buffer; 2º = diâmetro da capa protetora
D. 1º = mínimo necessário para monomodo

Qual declaração abaixo é verdadeira?
A. Monomodo pode usar LED e laser
B. Monomodo é mais caro que multimodo
C. Multimodo cruza distâncias mais longas
D. Multimodo é mais caro que monomodo

Qual é o requisito/preferência para cabeamento de rede blindado vs. sem blindagem?
A. Fabricantes preferem blindado
B. Fabricantes não têm preferência
C. Fabricantes preferem não blindado
D. Fabricantes cumprem normas locais (que determinam o cabeamento)

Uma conexão de alta velocidade (40 Gb) precisa ser feita entre dois edifícios (~600 m). Melhor cabo?
A. Cobre Cat 5E
B. Cobre Cat 6A
C. Fibra óptica monomodo
D. Fibra óptica multimodo

Qual é o principal requisito ao usar Free Space Optics (FSO)?
A. Linha de visada livre
B. Licença para operar
C. Distância mínima
D. Largura de banda fixa

O que causa a maioria dos incêndios em Data Centers?
A. Superaquecimento, conexões soltas, curto-circuito
B. Configurações de temperatura do AC, derramamentos de combustível, material de embalagem
C. Raios, distorção harmônica, configurações de temperatura do AC
D. Baixa umidade relativa, raios, temperatura do AC

Da lista abaixo, qual sensor detecta fumaça mais rapidamente?
A. Detector fotoelétrico
B. Detector de aspiração
C. Detector de ionização
D. Bulbo do Sprinkler

O bico dos Sprinklers usados em salas de computadores ativa a que temperatura?
A. 57 ºC (135 ºF)
B. 27 ºC (81 ºF)
C. 70 ºC (158 ºF)
D. Somente em contato direto com a chama

Um extintor de incêndio no Data Center é encontrado com a classificação tipo ABC. Isso é apropriado?
A. Sim
B. Depende da marca
C. Apenas para incêndios de classe A
D. Não

Olhando de dentro da sala de computadores, qual deve ser a direção de abertura da porta?
A. Para fora, se permitido pelas normas
B. Portas deslizantes são preferidas
C. Depende do tipo de sala
D. Para dentro, se permitido pelas normas

Qual é a exigência de uma instalação de FM200 (HFC-227)?
A. É um gás de alta pressão; bicos montados com dois suportes
B. Sistema de drenagem sob o piso elevado
C. Instalar os tanques perto do Data Center
D. Instalar Sprinklers de pré-ação na mesma sala que o FM200

Qual consideração de design deve ser implementada com um sistema de combate a incêndio baseado no Inergen?
A. Tampas de proteção ao redor dos bocais para evitar disparos acidentais
B. Instalar os tanques perto do Data Center
C. Usar Inergen apenas para incêndios não-elétricos
D. Válvulas de alívio de pressão na sala protegida

Um novo Data Center: sala com 6,5 m de altura (piso elevado ao forro). Qual sistema de combate a incêndio recomendar?
A. Novec 1230
B. FE13
C. Inergen
D. FM200

Onde devem ser localizados os sinais de saída de emergência?
A. Em cada porta
B. Depende da política do Data Center
C. Em cada porta de fuga e caminhos (setas)
D. Apenas na sala de computadores

Qual fórmula pode ser usada para definir o risco?
A. Risco = Tempo * Qualidade
B. Risco = Segurança * Criminalidade
C. Risco = Impacto * Probabilidade
D. Risco = Probabilidade * Custo

Qual é o requisito tanto para câmeras de CFTV quanto para equipamentos de gravação?
A. Mesma marca
B. Ambos dentro da sala de computadores
C. Ambos conectados a um UPS
D. Câmeras só fora; gravador em área segura

A sinalização da rota de fuga deve ser colocada onde?
A. Só nas portas de saída de emergência
B. Somente na entrada principal do Data Center
C. Em cada porta fornecendo um caminho
D. Em todas as portas, incluindo shafts e armários

Qual é a principal razão para instalar um sistema de monitoramento no Data Center?
A. Notar anormalidades rápido para agir e evitar desastres
B. Criar banco de dados de ativos
C. Gerenciamento automatizado de mudanças
D. Coletar dados para planejamento de capacidade

Os alarmes devem ter vários limites?
A. Não, todos são importantes
B. Sim, com limites por horário (fora do expediente)
C. Sim, por gravidade e por tempo
D. Não, só quando há discagem por voz

Qual é a principal diferença entre um EMS e um BMS?
A. EMS fornece alarmes locais; BMS locais e remotos
B. BMS monitora contatos secos; EMS também analógicos
C. EMS apenas monitora; BMS monitora e controla
D. BMS é autônomo; EMS pode ser redundante
"""

    # Processa o texto para extrair perguntas
    text = re.sub(r"\r", "", raw_text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n", text).strip()
    lines = [ln.strip() for ln in text.split("\n") if ln.strip()]

    questions = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.endswith("?") or ln.endswith(":"):
            q = ln
            collected = {}
            j = i + 1
            while j < len(lines) and len(collected) < 4:
                cur = lines[j]
                m = re.match(r"^([ABCD])\.\s*(.+)$", cur)
                if m:
                    letter = m.group(1)
                    text_opt = m.group(2).strip()
                    if letter not in collected:
                        collected[letter] = text_opt
                j += 1
            if len(collected) == 4:
                questions.append({
                    "Pergunta": q.replace(":", "?"),
                    "Alternativa A": collected.get("A", ""),
                    "Alternativa B": collected.get("B", ""),
                    "Alternativa C": collected.get("C", ""),
                    "Alternativa D": collected.get("D", ""),
                    "Resposta Correta": ""
                })
            i = j
        else:
            i += 1

    # Respostas corretas baseadas no conhecimento técnico sobre Data Centers
    correct_answers = [
        # Perguntas 1-10: Conceitos básicos e impacto nos negócios
        "C",  # 1. Tempo de inatividade tem impacto nos negócios - SIM
        "D",  # 2. Custo inatividade/hora = Receita/8760 (horas/ano)
        "B",  # 3. Problema comum: não prontos para tecnologia futura
        "A",  # 4. Principais causas: erros humanos e falhas equipamentos
        "A",  # 5. EMF pode causar falhas - SIM
        "B",  # 6. Norma instalação: ANSI/TIA-942
        "B",  # 7. Manutenção simultânea: Rated-3
        "D",  # 8. Normas locais sobrepõem internacionais
        "D",  # 9. Maior disponibilidade: Rated-4
        "B",  # 10. Deve verificar normas locais
        
        # Perguntas 11-20: Normas e seleção de site
        "A",  # 11. Esquema acreditação: Uptime Institute Tier
        "B",  # 12. Seleção site: necessidades atuais e futuras
        "B",  # 13. Antes seleção: análise de riscos
        "C",  # 14. Desembalagem: Holding Area
        "B",  # 15. Corredor serviço: caminhos para outras salas
        "A",  # 16. Telecomunicações: Meet-Me Room
        "D",  # 17. Servidor novo: área de testes
        "B",  # 18. Cortar piso: cruz, evitar linhas e cantos
        "C",  # 19. Folga AC: evitar transferência vibração
        "B",  # 20. Espaço mínimo piso: 60 cm
        
        # Perguntas 21-30: Infraestrutura física
        "A",  # 21. Carga prejudicial: Concentrada/Pontual
        "D",  # 22. Forros: ocultar, estética, retorno ar
        "A",  # 23. Espaço sprinklers: 46 cm
        "C",  # 24. Fio aterramento: trançado ou tira plana
        "A",  # 25. Iluminação: Lux
        "B",  # 26. Luminárias: corredor frio
        "C",  # 27. Intensidade mínima: 500 Lux
        "D",  # 28. Fluorescente: não conectar mesmo UPS do TI
        "C",  # 29. Iluminação emergência: fuga segura
        "A",  # 30. Problema teto: fumaça pode prejudicar
        
        # Perguntas 31-40: Iluminação e infraestrutura elétrica
        "D",  # 31. EPS vantagem: manutenção fácil centralizada
        "A",  # 32. Iluminação ajuda: atenção, fadiga, perigos
        "A",  # 33. ATS vs STS: STS tempo comutação rápido
        "A",  # 34. Fontes não sincronizadas: break-before-make
        "B",  # 35. Balanceamento fases: 10-15%
        "C",  # 36. BBT vantagem: flexibilidade
        "D",  # 37. Aterramento limpo: <1 Ohm
        "D",  # 38. Objetos aterrar: todos metálicos
        "C",  # 39. CMN recomendado: <1V (máx 3V)
        "B",  # 40. Reduzir CMN: UPS online dupla conversão
        
        # Perguntas 41-50: Infraestrutura elétrica
        "A",  # 41. Transformador isolador: próximo TI
        "C",  # 42. Fator de Forma: separação física componentes
        "B",  # 43. Proteção IP: 1º sólidos, 2º água, maior melhor
        "C",  # 44. THDv causa: THDi
        "B",  # 45. Fórmula correta: Watt = VA * FP
        "D",  # 46. Geradores: teste mensal e carga trimestral
        "B",  # 47. UPS dinâmico: autonomia <60s
        "C",  # 48. UPS confiável: Paralelo Redundante Isolado
        "B",  # 49. UPS VFD: Não adequado missão crítica
        "C",  # 50. Smart-mode: economia energia
        
        # Perguntas 51-60: UPS, baterias e monitoramento
        "A",  # 51. Baterias lítio: BMS
        "C",  # 52. Teste monobloco: SIM, status detalhado
        "A",  # 53. Termografia: riscos instalação elétrica
        "A",  # 54. Campos magnéticos: corrente elétrica
        "D",  # 55. Campo H segurança: 37,5 mG
        "C",  # 56. Par trançado EMF: pouco protege baixa frequência
        "A",  # 57. Evitar EMF: distância
        "C",  # 58. 1U altura: 1,75" (4,445 cm)
        "D",  # 59. Profundidade rack: tamanho equipamento TI
        "D",  # 60. Rack porta vidro: parte inferior
        
        # Perguntas 61-70: Racks e refrigeração
        "B",  # 61. 12kW rack: porta perfurada
        "A",  # 62. Cor racks: preto
        "B",  # 63. Rodízios rack: saias evitar mistura ar
        "B",  # 64. Maior carga energia: HVAC
        "C",  # 65. Temperatura ASHRAE: 18-27°C
        "B",  # 66. Temperatura AC: entrada de ar
        "D",  # 67. Alta umidade: corrosão
        "A",  # 68. Capacidade refrigeração: Ton (TR)
        "B",  # 69. TI gera: calor sensível
        "B",  # 70. Componentes refrigeração: evaporador, compressor, condensador, válvula
        
        # Perguntas 71-80: HVAC e refrigeração
        "B",  # 71. Air Handler: temperatura, umidade, contaminação
        "B",  # 72. AC piso elevado: perpendicular corredor frio
        "C",  # 73. Blanking panels: evitar vazamento ar
        "A",  # 74. Risco canalização: impacto racks vizinhos
        "C",  # 75. In-Row: com/sem piso, suplementar
        "C",  # 76. Confinamento existente: problemas supressão incêndio
        "A",  # 77. Confinamento preferido: corredor quente
        "B",  # 78. Falha água: sistemas resfriamento DX
        "B",  # 79. Água poço: baixa qualidade, baixa capacidade
        "C",  # 80. Lago retenção: quantidade fixa água
        
        # Perguntas 81-90: Cabeamento e conectividade
        "A",  # 81. Cabeamento estruturado: reduz risco, complica falhas
        "B",  # 82. Patch cord: mesmo nível ou superior
        "B",  # 83. 50/125 µm: diâmetro núcleo/revestimento
        "B",  # 84. Declaração verdadeira: monomodo mais caro
        "C",  # 85. Cabeamento blindado: fabricantes preferem não blindado
        "C",  # 86. 600m 40Gb: fibra monomodo
        "A",  # 87. FSO requisito: linha visada livre
        "A",  # 88. Incêndios causa: superaquecimento, conexões, curto
        "B",  # 89. Sensor rápido: detector aspiração
        "A",  # 90. Sprinkler temperatura: 57°C
        
        # Perguntas 91-102: Segurança e monitoramento (ajustado para 102 perguntas)
        "D",  # 91. Extintor ABC: Não apropriado
        "A",  # 92. Porta direção: para fora
        "A",  # 93. FM200: gás alta pressão, dois suportes
        "D",  # 94. Inergen: válvulas alívio pressão
        "C",  # 95. 6,5m altura: Inergen
        "C",  # 96. Sinais saída: cada porta e caminhos
        "C",  # 97. Risco fórmula: Impacto * Probabilidade
        "C",  # 98. CFTV e gravador: ambos no UPS
        "C",  # 99. Sinalização da rota de fuga em cada porta do caminho
        "A",  # 100. Monitoramento: notar anormalidades a tempo
        "C",  # 101. Alarmes com limites por gravidade e por tempo
        "C"   # 102. EMS só monitora; BMS monitora e controla
    ]
    
    df = pd.DataFrame(questions)
    
    # Aplicar respostas corretas
    if len(df) > 0:
        df["Resposta Correta"] = correct_answers[:len(df)]
    
    return df

def initialize_session_state():
    """Inicializa o estado da sessão"""
    if 'all_questions_df' not in st.session_state:
        st.session_state.all_questions_df = extract_all_questions()

    if 'questions_df' not in st.session_state:
        st.session_state.questions_df = st.session_state.all_questions_df
    
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    
    if 'user_answers' not in st.session_state:
        st.session_state.user_answers = {}
    
    if 'quiz_started' not in st.session_state:
        st.session_state.quiz_started = False
    
    if 'quiz_finished' not in st.session_state:
        st.session_state.quiz_finished = False
    
    if 'start_time' not in st.session_state:
        st.session_state.start_time = None
    
    if 'time_limit' not in st.session_state:
        st.session_state.time_limit = 60  # 60 minutos padrão para mais perguntas
    
    if 'questions_order' not in st.session_state:
        st.session_state.questions_order = list(range(len(st.session_state.questions_df)))

def reset_quiz():
    """Reinicia o quiz e devolve o banco completo de perguntas."""
    st.session_state.current_question = 0
    st.session_state.user_answers = {}
    st.session_state.quiz_started = False
    st.session_state.quiz_finished = False
    st.session_state.start_time = None
    st.session_state.questions_df = st.session_state.all_questions_df
    st.session_state.questions_order = list(range(len(st.session_state.questions_df)))
    _drop_stale_jump_keys(None)

def calculate_score():
    """Calcula a pontuação do quiz"""
    df = st.session_state.questions_df
    correct = 0
    total = len(df)
    
    # Corrigido: usar o índice original das perguntas, não o embaralhado
    for original_idx in range(len(df)):
        user_answer = st.session_state.user_answers.get(original_idx, "")
        correct_answer = df.iloc[original_idx]["Resposta Correta"]
        if user_answer == correct_answer:
            correct += 1
    
    return correct, total

def format_time(seconds):
    """Formata tempo em minutos:segundos"""
    minutes = int(seconds // 60)
    seconds = int(seconds % 60)
    return f"{minutes:02d}:{seconds:02d}"

def _drop_stale_jump_keys(active_key):
    """Apaga seletores 'Ir para' de outras perguntas.

    A key precisa mudar junto com a pergunta. Se ficar fixa, o Streamlit
    ignora o índice novo e o valor antigo desfaz o clique em Próxima.
    """
    for key in list(st.session_state.keys()):
        if isinstance(key, str) and key.startswith("jump_question_") and key != active_key:
            del st.session_state[key]

def main():
    initialize_session_state()
    
    # Header principal
    st.markdown("""
    <div class="main-header">
        <h1>🏢 Simulador Data Center - CDCP Completo</h1>
        <p>Todas as perguntas sobre Data Centers do curso TC Solutions - Versão Completa</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar com configurações
    with st.sidebar:
        st.header("⚙️ Configurações do Simulado")
        
        # Informações sobre o simulado completo
        total_questions = len(st.session_state.all_questions_df)
        st.success(f"🎯 **{total_questions} perguntas** disponíveis!")
        
        # Configurações do quiz
        max_questions = max(total_questions, 20)  # Garantir que max seja pelo menos 20
        default_questions = min(30, total_questions)
        
        num_questions = st.slider(
            "Número de perguntas",
            min_value=10,
            max_value=max_questions,
            value=default_questions,
            step=5
        )
        
        time_limit = st.selectbox(
            "Tempo limite (minutos)",
            [30, 45, 60, 90, 120],
            index=2
        )
        st.session_state.time_limit = time_limit
        
        randomize = st.checkbox("Embaralhar perguntas", value=True)
        st.session_state.randomize_questions = randomize
        
        # Informações sobre o quiz completo
        st.info(f"""
        **Simulado Completo:**
        - {total_questions} perguntas totais
        - Baseado no curso TC Solutions-CDCP
        - Cobertura completa dos tópicos
        
        **Tópicos abordados:**
        - Conceitos básicos e impacto nos negócios
        - Normas e classificações (Tier, ANSI/TIA-942)
        - Seleção de site e design
        - Infraestrutura física (pisos, forros, iluminação)
        - Infraestrutura elétrica (UPS, geradores, aterramento)
        - Refrigeração e HVAC
        - Racks e cabeamento
        - Segurança e combate a incêndio
        - Monitoramento e sistemas de gestão
        """)
        
        if st.button("🔄 Reiniciar Quiz", type="secondary"):
            reset_quiz()
            st.rerun()
    
    # Quiz não iniciado
    if not st.session_state.quiz_started:
        st.markdown("## 📋 Instruções do Simulado Completo")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            ### 📚 **Sobre o Simulado:**
            - **{total_questions} perguntas** do curso completo
            - Cobertura total dos tópicos de Data Center
            - Múltipla escolha (A, B, C, D)
            - Pontuação automática
            - Análise detalhada por categoria
            """)
        
        with col2:
            st.markdown(f"""
            ### ⏱️ **Configurações Atuais:**
            - **Perguntas:** {num_questions} de {total_questions}
            - **Tempo:** {time_limit} minutos
            - **Embaralhar:** {'Sim' if randomize else 'Não'}
            - **Aprovação:** 70% (mínimo)
            """)
        
        # Estatísticas das categorias
        st.markdown("### 📊 **Distribuição dos Tópicos:**")
        
        categories = {
            "🏢 Conceitos e Negócios": "Perguntas 1-4",
            "📋 Normas e Padrões": "Perguntas 5-12", 
            "🏗️ Infraestrutura Física": "Perguntas 13-32",
            "💡 Iluminação": "Perguntas 25-32",
            "⚡ Infraestrutura Elétrica": "Perguntas 33-50",
            "🌡️ Refrigeração e HVAC": "Perguntas 61-76",
            "🗄️ Racks e Equipamentos": "Perguntas 57-65",
            "🔌 Cabeamento e Conectividade": "Perguntas 77-85",
            "🔥 Segurança e Combate a Incêndio": "Perguntas 86-92",
            "📊 Monitoramento e Gestão": "Perguntas 93-98"
        }
        
        cols = st.columns(2)
        for i, (category, range_info) in enumerate(categories.items()):
            with cols[i % 2]:
                st.markdown(f"**{category}**  \n{range_info}")
        
        st.markdown("### 💡 **Dicas para o Sucesso:**")
        st.markdown("""
        1. **📖 Leia com atenção** - Cada pergunta e todas as alternativas
        2. **⏰ Gerencie seu tempo** - Você tem tempo suficiente, mas não desperdice
        3. **🎯 Não deixe em branco** - Sempre escolha uma alternativa
        4. **🧠 Use conhecimento prático** - Pense na aplicação real em Data Centers
        5. **🔍 Revise se possível** - Use tempo restante para conferir respostas
        6. **📚 Foque nos conceitos** - Normas, temperaturas, medidas, procedimentos
        """)
        
        if st.button("🚀 Iniciar Simulado Completo", type="primary", use_container_width=True, key="start_quiz"):
            st.session_state.quiz_started = True
            st.session_state.quiz_finished = False
            st.session_state.current_question = 0
            st.session_state.user_answers = {}
            st.session_state.start_time = datetime.now()
            full_df = st.session_state.all_questions_df
            n = min(int(num_questions), len(full_df))
            st.session_state.questions_df = full_df.head(n).copy()
            st.session_state.questions_order = list(range(n))
            if randomize:
                random.shuffle(st.session_state.questions_order)
            _drop_stale_jump_keys(None)
            st.rerun()
    
    # Quiz em andamento
    elif st.session_state.quiz_started and not st.session_state.quiz_finished:
        df = st.session_state.questions_df
        current_idx = st.session_state.questions_order[st.session_state.current_question]
        question_row = df.iloc[current_idx]
        
        # Timer
        if st.session_state.start_time:
            elapsed = (datetime.now() - st.session_state.start_time).total_seconds()
            remaining = (st.session_state.time_limit * 60) - elapsed
            
            if remaining <= 0:
                st.session_state.quiz_finished = True
                st.error("⏰ Tempo esgotado!")
                st.rerun()
            
            # Display do timer com cores
            timer_color = "#dc3545" if remaining < 300 else "#fd7e14" if remaining < 600 else "#28a745"
            col1, col2, col3 = st.columns([2, 1, 1])
            with col2:
                st.markdown(f"""
                <div style="text-align: center; font-size: 1.2rem; font-weight: bold; color: {timer_color};">
                    ⏰ {format_time(remaining)}
                </div>
                """, unsafe_allow_html=True)
        
        # Progresso detalhado
        progress = (st.session_state.current_question + 1) / len(df)
        st.progress(progress)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.write(f"**Pergunta {st.session_state.current_question + 1} de {len(df)}**")
        with col2:
            answered = len(st.session_state.user_answers)
            st.write(f"**Respondidas: {answered}/{len(df)}**")
        with col3:
            percentage_done = (answered / len(df)) * 100
            st.write(f"**Progresso: {percentage_done:.0f}%**")
        
        # Pergunta atual
        st.markdown(f"""
        <div class="question-container">
            <h3>❓ {question_row['Pergunta']}</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Opções de resposta com indicação da resposta atual
        options = ["A", "B", "C", "D"]
        current_answer = st.session_state.user_answers.get(current_idx, "")
        
        for option in options:
            option_text = question_row[f"Alternativa {option}"]
            button_style = ""
            if current_answer == option:
                button_style = "background-color: #d1ecf1; border-color: #bee5eb;"
            
            if st.button(
                f"{option}. {option_text}", 
                key=f"option_{option}",
                use_container_width=True,
                help=f"Clique para selecionar a alternativa {option}"
            ):
                st.session_state.user_answers[current_idx] = option
                st.rerun()
        
        # Resposta selecionada
        if current_answer:
            st.success(f"✅ **Resposta selecionada:** {current_answer}")
        else:
            st.warning("⚠️ **Nenhuma resposta selecionada para esta pergunta**")
        
        # Navegação melhorada
        col1, col2, col3, col4 = st.columns([2, 1, 1, 2])
        
        with col1:
            if st.session_state.current_question > 0:
                if st.button("⬅️ Pergunta Anterior", use_container_width=True, key="prev_question"):
                    st.session_state.current_question -= 1
                    st.rerun()
        
        with col2:
            # A key inclui a pergunta atual. Com uma key fixa, o Streamlit
            # reaproveita o número antigo e este if desfaz o avanço da Próxima.
            if len(df) > 10:
                jump_key = f"jump_question_{st.session_state.current_question}"
                _drop_stale_jump_keys(jump_key)
                jump_to = int(st.selectbox(
                    "Ir para:",
                    list(range(1, len(df) + 1)),
                    index=st.session_state.current_question,
                    key=jump_key,
                )) - 1
                if jump_to != st.session_state.current_question:
                    st.session_state.current_question = jump_to
                    st.rerun()
        
        with col3:
            # Quick save and continue
            if st.button("💾 Salvar", help="Salva a resposta atual"):
                if current_idx not in st.session_state.user_answers:
                    st.warning("Selecione uma resposta primeiro!")
                else:
                    st.success("Resposta salva!")
        
        with col4:
            if st.session_state.current_question < len(df) - 1:
                if st.button("Próxima Pergunta ➡️", use_container_width=True, key="next_question"):
                    st.session_state.current_question += 1
                    st.rerun()
            else:
                if st.button("🏁 Finalizar Simulado", type="primary", use_container_width=True, key="finish_quiz"):
                    st.session_state.quiz_finished = True
                    st.rerun()
        
        # Quick overview das respostas
        if st.expander("👀 Visão Geral das Respostas"):
            overview_data = []
            for i, idx in enumerate(st.session_state.questions_order):
                status = "✅" if idx in st.session_state.user_answers else "❌"
                answer = st.session_state.user_answers.get(idx, "Não respondida")
                overview_data.append([f"Pergunta {i+1}", status, answer])
            
            overview_df = pd.DataFrame(overview_data, columns=["Pergunta", "Status", "Resposta"])
            st.dataframe(overview_df, use_container_width=True)
    
    # Quiz finalizado
    else:
        st.markdown("## 🎯 Resultado do Simulado Completo")
        
        correct, total = calculate_score()
        percentage = (correct / total) * 100 if total > 0 else 0
        
        # Resultado geral com mais detalhes
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Acertos", f"{correct}/{total}")
        
        with col2:
            st.metric("Percentual", f"{percentage:.1f}%")
        
        with col3:
            if percentage >= 90:
                st.metric("Classificação", "Excelente", delta="90%+")
            elif percentage >= 80:
                st.metric("Classificação", "Muito Bom", delta="80%+")
            elif percentage >= 70:
                st.metric("Classificação", "Bom", delta="70%+")
            else:
                st.metric("Classificação", "Insuficiente", delta="<70%")
        
        with col4:
            if percentage >= 70:
                st.success("✅ APROVADO")
            else:
                st.error("❌ REPROVADO")
        
        # Análise detalhada por categorias
        st.markdown("### 📊 Análise Detalhada por Categorias")
        
        # Análise das respostas
        df = st.session_state.questions_df
        results_data = []
        
        for idx, row in df.iterrows():
            user_answer = st.session_state.user_answers.get(idx, "Não respondida")
            correct_answer = row["Resposta Correta"]
            is_correct = user_answer == correct_answer
            
            # Determinar categoria baseada no número da pergunta
            category = "Outras"
            if idx < 4:
                category = "Conceitos e Negócios"
            elif idx < 12:
                category = "Normas e Padrões"
            elif idx < 32:
                category = "Infraestrutura Física"
            elif idx < 50:
                category = "Infraestrutura Elétrica"
            elif idx < 65:
                category = "Racks e Equipamentos"
            elif idx < 76:
                category = "Refrigeração e HVAC"
            elif idx < 85:
                category = "Cabeamento"
            elif idx < 92:
                category = "Segurança e Incêndio"
            else:
                category = "Monitoramento"
            
            results_data.append({
                "Pergunta": row["Pergunta"][:60] + "..." if len(row["Pergunta"]) > 60 else row["Pergunta"],
                "Categoria": category,
                "Sua Resposta": user_answer,
                "Resposta Correta": correct_answer,
                "Status": "✅ Correto" if is_correct else "❌ Incorreto",
                "Pontos": 1 if is_correct else 0
            })
        
        results_df = pd.DataFrame(results_data)
        
        # Performance por categoria
        if not results_df.empty:
            category_performance = results_df.groupby("Categoria").agg({
                "Pontos": ["sum", "count"]
            }).round(2)
            category_performance.columns = ["Acertos", "Total"]
            category_performance["Percentual"] = (category_performance["Acertos"] / category_performance["Total"] * 100).round(1)
            category_performance = category_performance.sort_values("Percentual", ascending=False)
            
            st.markdown("#### 📈 Performance por Categoria:")
            st.dataframe(category_performance, use_container_width=True)
        
        # Tabela completa de resultados
        st.markdown("#### 📋 Resultados Detalhados:")
        st.dataframe(results_df, use_container_width=True)
        
        # Tempo total e estatísticas
        if st.session_state.start_time:
            total_time = (datetime.now() - st.session_state.start_time).total_seconds()
            time_per_question = total_time / total if total > 0 else 0
            
            col1, col2 = st.columns(2)
            with col1:
                st.info(f"⏱️ **Tempo total:** {format_time(total_time)}")
            with col2:
                st.info(f"⏱️ **Tempo por pergunta:** {time_per_question:.1f}s")
        
        # Feedback detalhado baseado na performance
        st.markdown("### 💬 Feedback Personalizado")
        
        if percentage >= 95:
            st.balloons()
            st.success("""
            🎉 **EXCELENTE!** Você demonstrou domínio excepcional dos conceitos de Data Center!
            - Conhecimento profundo em todas as áreas
            - Pronto para implementar soluções em Data Centers
            - Continue compartilhando seu conhecimento com outros profissionais
            """)
        elif percentage >= 85:
            st.success("""
            👏 **MUITO BOM!** Você tem conhecimento sólido sobre Data Centers!
            - Boa compreensão dos conceitos fundamentais
            - Algumas áreas podem ser aprofundadas
            - Continue estudando para alcançar a excelência
            """)
        elif percentage >= 70:
            st.warning("""
            👍 **APROVADO!** Você possui conhecimento básico adequado!
            - Fundamentos estabelecidos
            - Recomenda-se revisar áreas com menor performance
            - Continue estudando para melhorar sua expertise
            """)
        else:
            st.error("""
            📚 **NECESSÁRIO MAIS ESTUDO!** 
            - Recomenda-se revisar todo o material do curso
            - Foque nas categorias com menor performance
            - Considere fazer cursos complementares
            - Tente novamente após revisar o conteúdo
            """)
        
        # Recomendações de estudo baseadas na performance
        if not results_df.empty:
            weak_categories = category_performance[category_performance["Percentual"] < 70].index.tolist()
            if weak_categories:
                st.markdown("### 📚 Recomendações de Estudo:")
                st.warning(f"**Áreas para revisão:** {', '.join(weak_categories)}")
                
                study_tips = {
                    "Conceitos e Negócios": "Revise impacto de Data Centers nos negócios e cálculos de TCO",
                    "Normas e Padrões": "Estude ANSI/TIA-942, classificações Tier e normas locais",
                    "Infraestrutura Física": "Foque em pisos elevados, forros e especificações técnicas",
                    "Infraestrutura Elétrica": "Revise UPS, geradores, aterramento e qualidade de energia",
                    "Racks e Equipamentos": "Estude especificações de racks, unidades U e gestão térmica",
                    "Refrigeração e HVAC": "Revise temperaturas ASHRAE, sistemas de resfriamento e eficiência",
                    "Cabeamento": "Estude padrões de cabeamento estruturado e fibra óptica",
                    "Segurança e Incêndio": "Revise sistemas de detecção e supressão de incêndio",
                    "Monitoramento": "Foque em sistemas BMS/EMS e monitoramento de infraestrutura"
                }
                
                for category in weak_categories:
                    if category in study_tips:
                        st.info(f"**{category}:** {study_tips[category]}")
        
        # Botões para ações
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 Fazer Novo Simulado", type="primary", use_container_width=True):
                reset_quiz()
                st.rerun()
        
        with col2:
            if st.button("📊 Ver Estatísticas Detalhadas", use_container_width=True):
                st.session_state.show_detailed_stats = True
                st.rerun()

if __name__ == "__main__":
    main()
