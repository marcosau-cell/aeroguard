# AEROGUARD - Aviation Predictive Maintenance System

[English](README.md) | [Português (Brasil)](README.pt-BR.md) | [日本語](README.ja.md) | [Español](README.es.md)

**Sistema experimental de manutenção preditiva aeronáutica, voltado à pesquisa e à análise de dados de motores de aeronaves.**

**Status:** Fase inicial de pesquisa e planejamento | Projeto pessoal de portfólio

## 1. Visão geral

O AEROGUARD é um projeto independente de engenharia de software que busca investigar como a análise de dados, a inteligência artificial e o desenvolvimento de sistemas podem contribuir para o estudo da segurança e da confiabilidade na aviação.

A proposta é analisar dados históricos e simulados de sensores de motores aeronáuticos, identificar comportamentos anormais, estudar padrões de degradação e, futuramente, estimar a vida útil restante dos componentes (Remaining Useful Life — RUL).

Mais do que construir um painel de visualização, pretendo desenvolver um protótipo completo de pesquisa, fundamentado em dados científicos, experimentos reproduzíveis, resultados explicáveis, testes automatizados e documentação técnica.

## 2. Problema e motivação

Os componentes de uma aeronave estão sujeitos a desgaste e degradação ao longo do tempo. A análise de medições de sensores pode ajudar a identificar alterações no comportamento desses componentes e investigar possíveis falhas com antecedência.

Entretanto, a manutenção preditiva apresenta desafios importantes, como ruídos nas medições, mudanças nas condições de operação, falsos alarmes, falhas não detectadas e incertezas nas previsões.

O AEROGUARD pretende investigar como o processamento confiável de dados, os métodos analíticos transparentes e a rastreabilidade dos resultados podem ajudar a lidar com esses desafios.

## 3. Objetivos do projeto

- Investigar a degradação de motores aeronáuticos utilizando bases públicas de pesquisa.
- Identificar comportamentos anormais em sensores e analisar tendências de degradação.
- Desenvolver e avaliar modelos de estimativa da vida útil restante (RUL).
- Investigar falsos positivos, falsos negativos e incertezas nas previsões.
- Apresentar as evidências e limitações por trás dos resultados das análises.
- Manter experimentos reproduzíveis e um histórico rastreável das análises realizadas.

## 4. Base de dados científica

A pesquisa inicial utilizará o **NASA C-MAPSS (Commercial Modular Aero-Propulsion System Simulation)**, conjunto de dados disponibilizado publicamente pela NASA que contém medições de sensores e trajetórias simuladas de degradação de motores turbofan.

Os primeiros experimentos serão realizados com o subconjunto **FD001**, permitindo estabelecer uma base de referência mais simples e reproduzível antes de investigar condições operacionais mais complexas.

Os dados representam o comportamento de motores simulados, e não telemetria de aeronaves reais em operação.

## 5. Tecnologias propostas

| Tecnologia | Finalidade |
| --- | --- |
| Angular | Desenvolvimento do frontend e visualização interativa de dados. |
| NestJS | Backend, API REST e regras de negócio. |
| TypeScript | Linguagem principal de desenvolvimento da aplicação. |
| PostgreSQL | Armazenamento relacional dos dados de sensores e resultados das análises. |
| Python | Processamento de dados, análise estatística e futuros modelos de aprendizado de máquina. |
| Docker | Ambientes de desenvolvimento e publicação reproduzíveis. |
| GitHub Actions | Integração contínua e execução automatizada de testes. |
| Infraestrutura em nuvem | Hospedagem e demonstração pública futura, com provedor a definir. |

A arquitetura será definida progressivamente, considerando os resultados da pesquisa, os requisitos do sistema e os recursos computacionais disponíveis. Tecnologias complementares serão adotadas apenas quando houver justificativa técnica.

## 6. Primeiro protótipo (MVP) — Monitoramento de motores

A primeira versão terá como foco a compreensão, a validação e a visualização dos dados, antes da implementação de modelos preditivos.

- Importar e validar os registros do NASA C-MAPSS FD001.
- Armazenar os dados estruturados dos motores e sensores no PostgreSQL.
- Consultar o histórico individual de cada motor simulado por meio de uma API REST.
- Visualizar medições de sensores e suas tendências ao longo dos ciclos de operação.
- Registrar descobertas analíticas e documentar suas limitações.

## 7. Planejamento de desenvolvimento

| Etapa | Entregas previstas |
| --- | --- |
| 01 — Pesquisa e descoberta (atual) | Fundamentos de manutenção aeronáutica, revisão da literatura e exploração do conjunto de dados. |
| 02 — Engenharia de dados | Importação, validação, transformação e modelagem relacional dos dados. |
| 03 — Desenvolvimento da aplicação | API REST, frontend, monitoramento de motores e visualização de sensores. |
| 04 — Análise preditiva | Modelos estatísticos de referência, detecção de anomalias e estimativa de RUL. |
| 05 — Avaliação e explicabilidade | Avaliação dos modelos, análise de erros, incerteza e rastreabilidade. |
| 06 — Publicação e qualidade profissional | Testes automatizados, CI/CD, publicação e documentação técnica. |

## 8. Metodologia de avaliação

Os experimentos futuros compararão modelos simples de referência com abordagens mais avançadas. As estimativas de vida útil restante serão avaliadas por métricas como o erro absoluto médio (MAE) e a raiz do erro quadrático médio (RMSE).

O desempenho dos alertas será avaliado por métricas de classificação adequadas, quando houver uma definição justificável dos eventos e rótulos de referência disponíveis.

Os conjuntos de treinamento, validação e teste serão separados adequadamente por motor, para reduzir o risco de vazamento de dados (data leakage). Os resultados, hipóteses, versões dos modelos e limitações experimentais serão documentados. Nesta fase, ainda não há resultados de desempenho a apresentar.

## 9. Estado atual

O projeto encontra-se na fase de pesquisa e descoberta. O conjunto de dados da NASA já foi obtido, e os estudos iniciais estão concentrados nas estratégias de manutenção, na detecção de anomalias, na degradação de componentes e no conceito de vida útil restante.

O MVP, a arquitetura da aplicação, os testes automatizados, os modelos preditivos e a publicação são entregas planejadas, ainda não implementadas ou validadas.

## 10. Sobre o desenvolvedor

Atualmente, curso Desenvolvimento Full Stack pelo SENAI, em parceria com a Petrobras, e cursei cinco períodos de Ciência da Computação, com a graduação atualmente trancada.

O AEROGUARD é um projeto pessoal e independente do curso, por meio do qual pretendo aprofundar meus conhecimentos em arquitetura de software, bancos de dados relacionais, Python, engenharia de dados, aprendizado de máquina e boas práticas profissionais de desenvolvimento.

Meu objetivo é participar ativamente de todas as etapas, desde a pesquisa e o planejamento até a implementação, os testes e a documentação, compreendendo as decisões técnicas tomadas ao longo do desenvolvimento.

Também pretendo utilizar o projeto como parte do meu portfólio profissional para futuras oportunidades no Brasil, no Japão e em outros países.

## 11. Segurança e limitações

O AEROGUARD é um protótipo experimental de caráter educacional e científico. Não possui certificação aeronáutica, não é uma ferramenta operacional de manutenção e não deve ser utilizado para tomar decisões reais de manutenção ou aeronavegabilidade.

O projeto não substitui engenheiros, profissionais qualificados, procedimentos de manutenção aprovados ou sistemas certificados.

## 12. Referências iniciais

- [NASA — C-MAPSS Jet Engine Simulated Data](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data)
- [NASA — Prognostics Center of Excellence Data Set Repository](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/)
- Saxena et al. (2008). [Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation](https://doi.org/10.1109/PHM.2008.4711414).

---

**Visão de longo prazo:** construir um protótipo de pesquisa reproduzível que demonstre como a engenharia de software e a análise responsável de dados podem contribuir para o estudo da manutenção, da segurança e da confiabilidade aeronáutica.

*Pensar grande, começar pequeno e evoluir continuamente.*
