"""Nome em português e grupo de cada componente no site, na ordem do menu."""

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
        "DSLoading": "Carregamento",
    },
    "Dados": {
        "DSTable": "Tabela",
        "DSDetailList": "Lista de detalhes",
        "DSStatCard": "Card de número",
    },
    "Gráficos": {"DSBarChart": "Gráfico de barras"},
    "Navegação": {"DSSidebar": "Barra lateral"},
    "Estrutura": {
        "DSContainer": "Container",
        "DSCollapsibleCard": "Card recolhível",
        "DSSectionHeader": "Cabeçalho de seção",
        "DSScrollArea": "Área de rolagem",
        "DSScrollBar": "Barra de rolagem",
        "DSLabel": "Texto",
    },
    "Imagens": {
        "DSIconLabel": "Ícone",
        "DSAvatar": "Avatar",
        "DSAvatarProfile": "Perfil",
        "DSCircle": "Círculo",
    },
}
