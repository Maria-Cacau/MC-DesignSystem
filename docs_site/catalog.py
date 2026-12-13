"""Estrutura do site: grupos e nomes dos componentes, e os textos da wiki que entram."""

CATALOG: dict[str, dict[str, str]] = {
    "Ações": {
        "DSButton": "Botão",
        "DSSegmented": "Segmentado",
        "DSTabs": "Abas",
    },
    "Entradas": {
        "DSTextInput": "Campo de texto",
        "DSAreaInput": "Área de texto",
        "DSDateInput": "Data",
        "DSSelectInput": "Seleção",
        "DSCheckbox": "Checkbox",
        "DSInputGroup": "Grupo de entrada",
    },
    "Feedback": {
        "DSNotice": "Aviso",
        "DSBadge": "Badge",
        "DSProgressBar": "Barra de progresso",
        "DSStatusBar": "Barra de status",
        "DSDialog": "Diálogo",
        "DSEmptyState": "Estado vazio",
    },
    "Dados": {
        "DSTable": "Tabela",
        "DSDetailList": "Lista de detalhes",
        "DSStatCard": "Card de número",
        "DSBarChart": "Gráfico de barras",
    },
    "Navegação": {"DSSidebar": "Barra lateral"},
    "Estrutura": {
        "DSContainer": "Container",
        "DSSectionHeader": "Cabeçalho de seção",
        "DSScrollArea": "Área de rolagem",
        "DSLabel": "Texto",
    },
    "Imagens": {
        "DSIconLabel": "Ícone",
        "DSAvatar": "Avatar",
        "DSAvatarProfile": "Perfil",
        "DSCircle": "Círculo",
    },
}

WIKI: dict[str, dict[str, str]] = {
    "Regras": {
        "Arquitetura": "Arquitetura",
        "Componentes": "Componentes",
        "Novo-componente": "Novo componente",
        "Docstrings": "Docstrings",
        "Testes": "Testes",
    },
    "Decisões": {
        "Decisões": "Todas as decisões",
        "ADR-0001-Pacote-proprio": "0001 · Pacote próprio",
        "ADR-0002-Paleta-sem-logica-de-cor": "0002 · Paleta sem lógica de cor",
        "ADR-0003-Sem-opacidade-em-tokens": "0003 · Sem opacidade em tokens",
        "ADR-0004-Snapshots-so-no-Windows": "0004 · Snapshots só no Windows",
        "ADR-0005-Fontes": "0005 · Fontes",
        "ADR-0006-Assets-no-MC-Assets": "0006 · Assets no MC-Assets",
        "ADR-0007-Testes-pytest-qt": "0007 · Testes com pytest-qt",
        "ADR-0008-Docstrings-pt-BR": "0008 · Docstrings em pt-BR",
        "ADR-0009-Dialogo-nativo-com-DS": "0009 · Diálogo nativo",
        "ADR-0010-Fluxo-de-branches": "0010 · Fluxo de branches",
        "ADR-0011-Site-de-documentacao": "0011 · Site de documentação",
    },
}
