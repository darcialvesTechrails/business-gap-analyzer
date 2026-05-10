📊 Business Gap Analyzer
Sistema interativo para análise de oportunidades de mercado utilizando dados georreferenciados, com visualização em mapa e dashboard analítico construído em Streamlit.
________________________________________
🚀 Visão geral
O Business Gap Analyzer é uma aplicação que permite analisar dados de negócios com foco em:
•	Identificação de áreas com potencial de mercado 
•	Visualização geográfica de pontos comerciais 
•	Filtragem dinâmica de dados 
•	Análise exploratória interativa 
________________________________________
🧠 Objetivo do projeto
O objetivo é facilitar a identificação de “gaps de mercado” (regiões com baixa ou alta concentração de negócios), auxiliando decisões estratégicas baseadas em dados.
________________________________________
🛠️ Tecnologias utilizadas
•	Python 
•	Streamlit 
•	Pandas 
•	Plotly Express 
•	Folium 
•	Streamlit-Folium 
•	Geoprocessamento básico 
________________________________________
📁 Estrutura do projeto
├── data/
│   └── processed/
│       └── businesses.csv
├── src/
│   └── maps.py
├── app/
│   └── main.py
├── requirements.txt
└── README.md
________________________________________
📊 Funcionalidades
🔎 Exploração de dados
•	Preview dos dados carregados 
•	Visualização das colunas disponíveis 
•	Dataset filtrável dinamicamente 
🎛️ Filtros interativos
•	Seleção de qualquer coluna como filtro 
•	Multi-seleção de valores 
•	Atualização em tempo real 
📈 Visualização de dados
•	Gráficos de distribuição com Plotly 
•	Análise de frequência por categoria 
🗺️ Análise geográfica
•	Mapa interativo com Folium 
•	Visualização de pontos de negócios 
•	Heatmap ou pontos individuais 
•	Controle de raio de análise (100m até 10km) 
________________________________________
🗂️ Fonte dos dados
•	Arquivo utilizado: data/processed/businesses.csv 
•	Campos principais: 
o	latitude 
o	longitude 
o	atributos categóricos diversos 
________________________________________
▶️ Como executar o projeto
# clonar repositório
git clone https://github.com/seuusuario/business-gap-analyzer.git

# acessar pasta
cd business-gap-analyzer

# instalar dependências
pip install -r requirements.txt

# rodar aplicação
streamlit run app/main.py
________________________________________
📌 Destaques técnicos
•	Uso de filtros dinâmicos com Streamlit 
•	Integração de mapas interativos com Folium 
•	Análise exploratória de dados em tempo real 
•	Estrutura modular com separação em src/ 
•	Conversão e limpeza robusta de dados geográficos 
________________________________________
📷 Demonstração
 
<img width="1090" height="300" alt="image" src="https://github.com/user-attachments/assets/2e19f602-e1a6-4fb2-992d-56f28989963c" />
<img width="1090" height="285" alt="image" src="https://github.com/user-attachments/assets/b6a2386a-d62a-4601-b551-9afd14a704ca" />
<img width="1090" height="169" alt="image" src="https://github.com/user-attachments/assets/e8793c23-dad4-46ec-93f4-be355e3b5ffb" />
<img width="1090" height="287" alt="image" src="https://github.com/user-attachments/assets/ffe92e60-1709-4049-bdbd-5be701f6ff1a" />


________________________________________
💡 Possíveis melhorias futuras
•	Integração com APIs de dados reais (Google Places, OpenStreetMap) 
•	Clusterização de pontos (K-Means geográfico) 
•	Exportação de relatórios em PDF 
•	Filtro por distância geográfica entre pontos 
•	Deploy em cloud (Streamlit Cloud / AWS) 
________________________________________
👤 Autor
Darci Pereira Alves
GitHub: https://github.com/darcialvesTechrails
LinkedIn: https://linkedin.com/in/darci-pereira-alves46
