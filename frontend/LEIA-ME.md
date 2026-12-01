# Nossa Rota — front-end HTML e CSS

## Como abrir
1. Extraia todo o ZIP para uma pasta.
2. Abra `index.html` com dois cliques no navegador.
3. Mantenha `styles.css` e a pasta `assets` ao lado dos arquivos HTML.

Não precisa instalar Python, Node, bibliotecas ou servidor. No VS Code, também é possível abrir a pasta e usar a extensão Live Server.

## Arquivos
- `index.html`: início e categorias.
- `resultados.html`: catálogo completo.
- `materiais.html`, `servicos.html`, `sobras.html`: catálogo com categoria inicialmente selecionada.
- `comparar.html`: comparação fixa entre algodão cru e tricoline lisa.
- `detalhes-*.html`: cinco ofertas com descrição e contato fictício.
- `cadastro.html`: cadastro de usuário e empresa.
- `anunciar.html`: formulário com campos por categoria.
- `conexoes.html`: histórico ilustrativo.
- `styles.css`: estilos, identidade visual, filtros e responsividade.
- `assets`: logo original extraída do wireframe e fontes locais DejaVu Sans.

## O que funciona nesta entrega
Navegação entre páginas, links para categorias e detalhes, filtros combinados de categoria/cidade/entrega feitos em CSS, seleção de campos de anúncio por categoria e abertura do aviso de privacidade. Interface adaptada para celular, tablet e computador. Funciona sem internet; não utiliza JavaScript.

Filtros usam `:has()`, suportado em navegadores modernos. Os filtros são locais à página: use o botão Voltar do navegador para recuperar o estado anterior; o link Voltar ao catálogo abre o catálogo completo e não persiste os filtros.

## Limites do protótipo
As ofertas são fictícias. As imagens de produtos são ilustrações em CSS. Busca por texto, comparação dinâmica, login, criação de conta, upload, publicação e histórico real ainda precisam de JavaScript/back-end. Os campos de busca da página inicial são ilustrativos e não são enviados ao catálogo. Botões de criação/publicação estão desativados para não indicar operações que não acontecem. A seleção de arquivos de imagem não envia fotos.

## Identidade visual
Logo original preservada. Paleta: #C4CCBC (verde), #D98B2B (ocre), #D9A273 (areia), #F2884B (laranja), #F2F2F2 (cinza). Texto escuro para legibilidade; DejaVu Sans regular e negrito hospedadas localmente. A licença da fonte está em `assets/LICENCA-DejaVu.txt`.

## Personalizar e integrar
Edite textos e campos nos arquivos HTML. Altere as variáveis no início de `styles.css` para personalizar o tema. Na etapa de integração, conecte os formulários à API, valide os dados no servidor, implemente autenticação e carregue o catálogo a partir do banco. Apenas então habilite os botões e substitua os avisos de demonstração. Não adicione confirmação de sucesso antes de receber a resposta do servidor.

Base: dossiê e wireframe Nossa Rota fornecidos pela equipe do Projeto Integrador SENAC PE, ADS 2026.2. Esta entrega traduz as telas em código sem incluir pagamentos, reputação ou compras coletivas, previstos para evolução do projeto.

## Verificação desta entrega
Verificadas 14 páginas quanto a arquivos referenciados, âncoras, identificadores únicos e associação dos rótulos. A conferência visual em navegador não pôde ser executada neste ambiente; recomenda-se abrir o protótipo no Chrome, Edge ou Firefox atual e revisar em computador e celular.
