# HOPCORE Neon Dashboard para Mycodo

Conjunto de widgets funcionais para monitoramento e controle de um cultivo hidropônico no Mycodo 8.17 ou posterior. Os módulos não simulam medições: eles consultam os endpoints autenticados do Mycodo, usam os dispositivos já cadastrados e preservam o sistema nativo de permissões.

## Recursos

- Cartões de temperatura, umidade, VPD, pH, EC ou qualquer outra medição cadastrada;
- limites mínimo e máximo com estados `Ideal`, `Próximo do limite` e `Alerta`;
- data e hora da última leitura e acesso ao histórico;
- controle liga/desliga de canais de relé com confirmação opcional;
- leitura periódica do estado real da saída;
- câmera ao vivo integrada à rota `/video_feed`;
- cabeçalho com atalhos para sensores, atuadores, histórico e câmeras;
- responsividade, suporte a redução de movimento e estados sem dados;
- reorganização, redimensionamento e persistência pelo GridStack nativo do Mycodo.

## Compatibilidade

- Mycodo 8.17 ou posterior;
- navegador moderno;
- permissões de visualização para medições e câmera;
- permissão `edit_controllers` para comandos manuais de atuadores;
- câmera compatível com transmissão para o widget de vídeo ao vivo.

## Instalação

1. Baixe estes quatro arquivos individualmente:
   - `mycodo_custom_widget_hopcore_header.py`;
   - `mycodo_custom_widget_hopcore_measurement.py`;
   - `mycodo_custom_widget_hopcore_output.py`;
   - `mycodo_custom_widget_hopcore_camera.py`.
2. No Mycodo, abra **Configurar → Widgets → Widgets personalizados**.
3. Importe cada arquivo `.py`.
4. Abra ou crie um painel em **Dados → Painéis**.
5. Adicione uma instância de **HOPCORE Neon – Cabeçalho**.
6. Adicione cinco instâncias de **HOPCORE Neon – Sensor** e associe-as às medições reais.
7. Adicione instâncias de **HOPCORE Neon – Atuador** para os canais liga/desliga necessários.
8. Adicione **HOPCORE Neon – Câmera ao vivo** ou o widget Câmera nativo.
9. Arraste pela barra superior e redimensione pelos cantos inferiores. O Mycodo salva o layout automaticamente enquanto o painel estiver desbloqueado.

## Tema completo

O arquivo [`hopcore_neon.css`](../../custom_themes/HOPCORE%20Neon/hopcore_neon.css) estiliza também menus, formulários e modais.

1. Copie todo o conteúdo do arquivo CSS.
2. No Mycodo, abra **Configurar → Geral**.
3. Cole em **CSS personalizado** e salve.
4. Selecione um tema escuro para obter o contraste previsto.

## Configuração inicial sugerida

| Cartão | Ícone | Cor | Limite mínimo | Limite máximo |
|---|---|---:|---:|---:|
| Temperatura | Temperatura | Vermelho coral | 22 °C | 26 °C |
| Umidade relativa | Umidade/Água | Azul | 50% | 60% |
| VPD | VPD/Ar | Violeta | Definir conforme fase | Definir conforme fase |
| pH | pH | Verde | 5,5 | 6,2 |
| EC | EC/Energia | Amarelo | Definir conforme solução | Definir conforme solução |

Os limites de VPD e EC devem seguir a cultivar, o estágio fenológico, a solução nutritiva e o método de cultivo adotados. Os cartões apenas sinalizam desvios; as regras de automação permanecem sob responsabilidade das Funções e PIDs do Mycodo.

## Segurança operacional

- Os botões do widget de atuador enviam comandos reais.
- Mantenha **Confirmar comandos** habilitado durante a validação.
- Configure permissões individuais no Mycodo.
- Use intertravamentos independentes para aquecimento, bombas, dosagem e cargas críticas.
- A instalação elétrica e os relés de potência devem ser especificados e montados por pessoa qualificada.

## Câmera

O widget HOPCORE usa `/video_feed/<camera_id>`, portanto é indicado para câmeras com stream. Para captura periódica, imagem fixa ou timelapse, use o widget Câmera nativo; o CSS HOPCORE também estiliza o cartão nativo.

## Arquitetura

| Recurso | Integração usada |
|---|---|
| Medições | `GET /last/<device>/<type>/<measurement>/<max_age>` |
| Estado da saída | `GET /outputstate_unique_id/<output>/<channel>` |
| Comando do relé | `GET /output_mod/<output>/<channel>/<state>/sec/0` |
| Câmera | `GET /video_feed/<camera>` |
| Histórico | página nativa `/graph-async` |
| Layout | GridStack e `/save_dashboard_layout` nativos |

Todas essas rotas continuam protegidas pela autenticação e pelas verificações de permissão do Mycodo.
