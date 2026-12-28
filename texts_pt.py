"""
Textes du site en portugais (Portugal), tutoiement comme dans l'app (25/12/2026).
L'app n'existe pas encore en portugais : les noms des menus de l'app sont laissés en anglais.
À faire relire par un natif, surtout les pages légales.
"""


def texts(PUBLISHER: str, MAIL: str, EMAIL: str, HOST: str) -> dict:
    return {
        "lang_name": "Português",
        "tagline": "Cada presente conta",
        "updated": "28 de dezembro de 2026",
        "terms_updated": "28 de dezembro de 2026",
        "updated_label": "Última atualização:",
        "og_locale": "pt_PT",
        "nav": {"privacy": "Privacidade", "terms": "Termos de utilização", "support": "Suporte",
                "legal": "Informações legais", "delete": "Eliminar a minha conta"},
        "home": {
            "title": "MemoGift — Cada presente conta",
            "description": "O MemoGift guarda os teus cartões e vales de oferta, avisa-te antes de expirarem e reúne a tua lista de desejos e ideias de presentes num só lugar.",
            "intro": "Nunca mais deixes um vale de oferta expirar. O MemoGift guarda os teus cartões e vales de oferta, avisa-te antes da data de validade e reúne a tua lista de desejos e as tuas ideias de presentes num só lugar.",
            "soon": "Brevemente na App Store",
        },
        "privacy": {
            "title": "Política de privacidade",
            "body": f"""
<p class="lead">O MemoGift foi criado para guardar os teus presentes — e os teus dados — em segurança. Esta página explica, de forma simples, que dados a app utiliza, porquê, e quais são os teus direitos.</p>

<h2>Quem é responsável pelos teus dados?</h2>
<p>A app MemoGift é publicada por {PUBLISHER}, a título particular. Para qualquer questão sobre os teus dados: {MAIL}.</p>

<h2>Os dados que utilizamos</h2>
<h3>A tua conta</h3>
<ul>
  <li>O teu endereço de e-mail e a tua palavra-passe (a palavra-passe é cifrada: ninguém a consegue ler, nem nós).</li>
  <li>O teu nome próprio e, se o indicares, o teu apelido.</li>
  <li>As tuas preferências: idioma da app, lembretes ativados ou não.</li>
  <li>Se iniciares sessão com a Apple ou a Google: o endereço de e-mail que nos transmitem (com a Apple, pode ser um endereço de reencaminhamento se escolheres ocultar o teu e-mail) e o teu nome, se o partilharem. Nunca recebemos a tua palavra-passe da Apple ou da Google.</li>
</ul>
<h3>O que guardas na app</h3>
<ul>
  <li>Os teus presentes: nome, código ou referência, montante e moeda, data de validade, «oferecido por», ocasião, site, notas.</li>
  <li>A tua lista de desejos e as tuas ideias de presentes, incluindo o nome próprio das pessoas a quem queres oferecer algo.</li>
  <li>As fotos e os PDF que anexas (no máximo 5 por elemento).</li>
</ul>
<p>A partir da versão 1.2 da app:</p>
<ul>
  <li>As pessoas que te são próximas: nome, relação, datas importantes (aniversário, dia do nome, casamento…) e os orçamentos de presentes que anotas.</li>
  <li>O teu país e o teu fuso horário, para calcular as festas e enviar os lembretes à hora certa.</li>
  <li>A tua foto de perfil, se adicionares uma. É visível para as pessoas ligadas à tua conta.</li>
</ul>
<h3>Os teus contactos (opcional, a partir da versão 1.2)</h3>
<p>Se escolheres importar datas, o MemoGift lê no teu telemóvel os nomes e as datas dos teus contactos. Só os nomes e as datas que selecionas são guardados na tua conta. Os números, moradas e e-mails não são lidos. Podes retirar esta autorização a qualquer momento nas definições do telemóvel.</p>
<h3>O que partilhas</h3>
<p>Nada é partilhado sem uma ação tua. Um vale ou uma lista que partilhas é visível para as pessoas escolhidas, com as suas fotos e PDF. Uma lista partilhada por ligação é visível para qualquer pessoa que tenha essa ligação; podes desativá-la. Se alguém reservar um presente sem conta, guardamos o nome indicado, e uma chave fica no navegador dessa pessoa para lhe permitir anular. Se adicionares o MemoGift ao teu calendário, o teu serviço de calendário lê as datas escolhidas.</p>
<h3>O que não utilizamos</h3>
<ul>
  <li>Nenhuma publicidade, nenhum rastreio publicitário, nenhuma venda de dados.</li>
  <li>Sem localização. Os teus contactos só são lidos se pedires a importação.</li>
  <li>A câmara só é usada para fotografar um vale ou ler o seu código, quando o decides. A leitura é feita no teu telemóvel.</li>
</ul>

<h2>Porque utilizamos estes dados</h2>
<ul>
  <li>Para a app funcionar: criar a tua conta, guardar e mostrar os teus presentes, desejos e ideias nos teus dispositivos.</li>
  <li>Para te lembrar das datas de validade dos teus presentes, se o permitires.</li>
  <li>Para responder aos teus pedidos de suporte.</li>
</ul>
<p>Este tratamento é necessário para te prestar o serviço que pediste ao criar a tua conta (execução de um contrato, artigo 6.º, n.º 1, alínea b), do RGPD).</p>

<h2>Onde são guardados os teus dados?</h2>
<p>Os teus dados e ficheiros estão alojados na <strong>Supabase</strong>, o nosso fornecedor de base de dados e alojamento, num centro de dados situado na <strong>União Europeia (Irlanda)</strong>. A Supabase está vinculada a um acordo de tratamento de dados conforme ao RGPD. Cada utilizador só pode aceder aos seus próprios dados e ao que as pessoas próximas partilham consigo: é a própria base de dados que o garante. As fotos e os PDF ficam num espaço privado, acessível apenas através de ligações temporárias. As trocas entre a app e os servidores são cifradas (HTTPS).</p>
<p>Se alguns dados tiverem de ser tratados fora da União Europeia, isso só acontecerá com as garantias previstas pelo RGPD (por exemplo, as cláusulas contratuais-tipo da Comissão Europeia).</p>
<p>Os lembretes são programados no teu telemóvel ou enviados pelo nosso servidor, por notificação ou por e-mail (presentes e datas importantes). As notificações enviadas pelo nosso servidor passam pela Expo e depois pela Apple ou pela Google, que recebem um identificador técnico do telemóvel e o texto da mensagem. Não é usado nenhum servidor de publicidade ou de rastreio.</p>
<h3>Os nossos outros prestadores</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, França) envia os e-mails relacionados com a tua conta (confirmação do registo, palavra-passe esquecida, palavra-passe alterada) e, se os tiveres ativado, os lembretes de expiração por e-mail. A Brevo recebe apenas o teu endereço de e-mail, o teu nome próprio e o conteúdo dessas mensagens (num lembrete: nome, saldo e data de validade dos presentes em causa).</li>
  <li><strong>Apple</strong> e <strong>Google</strong>, se escolheres iniciar sessão com elas: o início de sessão segue as suas próprias regras de privacidade. Recebemos apenas as informações descritas acima.</li>
  <li><strong>Expo</strong> (650 Industries, Estados Unidos), a ferramenta com que a app é construída, fornece as atualizações da app. Para isso, recebe informações técnicas (versão da app, tipo de telemóvel e de sistema), sem ligação ao conteúdo da tua conta.</li>
</ul>

<h2>Durante quanto tempo os guardamos</h2>
<p>Os teus dados são guardados enquanto a tua conta existir. Quando eliminas um presente, um desejo, uma ideia ou um ficheiro, ele é apagado. Quando eliminas a tua conta (Profile → Delete my account), todos os teus dados e ficheiros são apagados definitivamente.</p>

<h2>Os teus direitos</h2>
<p>Podes, a qualquer momento, aceder aos teus dados, corrigi-los, eliminá-los, pedir para os receber num formato legível (portabilidade) ou opor-te a um tratamento. A maior parte destas ações faz-se diretamente na app. Para o resto, escreve para {MAIL}: respondemos no prazo de um mês.</p>
<p>Se considerares que os teus direitos não foram respeitados, podes apresentar uma reclamação à CNPD (<a href="https://www.cnpd.pt">www.cnpd.pt</a>) ou à autoridade de proteção de dados do teu país.</p>

<h2>Alterações</h2>
<p>Se esta política mudar, a data no topo da página será atualizada. Em caso de alteração importante, avisamos-te na app.</p>
""",
        },
        "terms": {
            "title": "Termos de utilização",
            "body": f"""
<p class="lead">Ao utilizares o MemoGift, aceitas estes termos. Quisemos que fossem curtos e claros.</p>

<h2>1. O serviço</h2>
<p>O MemoGift é uma app que te ajuda a acompanhar os teus cartões e vales de oferta, as suas datas de validade, a tua lista de desejos e as tuas ideias de presentes. A app é publicada por {PUBLISHER}. É gratuita, com uma subscrição opcional: MemoGift Premium.</p>

<h2>2. MemoGift Premium (subscrição opcional)</h2>
<p>A versão gratuita permite guardar um número limitado de vales, ideias, listas e pessoas queridas com datas; os limites em vigor são indicados na app. O MemoGift Premium elimina esses limites e acrescenta funções: convidar as pessoas queridas a ligar a conta delas, escolher quando receber os lembretes por e-mail, ver as tuas datas no teu calendário e acompanhar os teus orçamentos de presentes.</p>
<ul>
  <li><strong>Duração e preço</strong>: a subscrição é mensal ou anual. O preço é indicado na app antes de qualquer compra. O pagamento é cobrado pela Apple ou pela Google na tua conta da App Store ou do Google Play, no momento em que confirmas a compra.</li>
  <li><strong>Renovação</strong>: a subscrição renova-se automaticamente pela mesma duração, exceto se a cancelares pelo menos 24 horas antes do fim do período em curso.</li>
  <li><strong>Cancelamento</strong>: podes cancelar a qualquer momento nas definições de subscrições da App Store ou do Google Play. O Premium continua ativo até ao fim do período já pago. Eliminar a app ou a tua conta MemoGift não cancela a subscrição.</li>
  <li><strong>Reembolsos</strong>: os pedidos são tratados pela Apple ou pela Google, segundo as regras delas. Os teus direitos legais, incluindo um eventual direito de livre resolução, mantêm-se.</li>
  <li><strong>Quando a subscrição termina</strong>: tudo o que guardaste continua acessível. As funções Premium param e deixas de poder acrescentar algo acima dos limites gratuitos.</li>
  <li><strong>Alterações de preço</strong>: a Apple ou a Google avisa-te com antecedência e pede o teu consentimento quando a lei ou as regras delas o exigem.</li>
</ul>

<h2>3. A tua conta</h2>
<ul>
  <li>Crias uma conta com um endereço de e-mail válido e uma palavra-passe que manténs em segredo.</li>
  <li>És responsável pelo que é feito a partir da tua conta.</li>
  <li>Podes eliminar a tua conta a qualquer momento a partir da app (Profile → Delete my account).</li>
</ul>

<h2>4. Os teus conteúdos</h2>
<p>As informações, fotos e documentos que guardas pertencem-te. Autorizas-nos apenas a guardá-los e a mostrá-los para ti, para que a app funcione. Guarda apenas conteúdos que tenhas o direito de utilizar, e nada ilegal. Se partilhares uma lista ou um vale, também o mostramos às pessoas que escolheste, ou a quem tiver a ligação de uma lista.</p>

<h2>5. Os lembretes</h2>
<p>O MemoGift ajuda-te a não te esqueceres, mas não pode garantir que cada lembrete chegue (notificações desativadas, telemóvel desligado, definições do sistema…). Verifica sempre a data de validade indicada pelo emissor do vale: continuas responsável por utilizar os teus presentes a tempo.</p>

<h2>6. Cartões e vales de oferta</h2>
<p>O MemoGift não emite, não vende e não troca cartões de oferta, e não está ligado a nenhuma marca ou loja. Os montantes, códigos e datas são os que introduzes. Para qualquer questão sobre um vale (saldo, validade, utilização), contacta a loja que o emitiu.</p>

<h2>7. Disponibilidade</h2>
<p>Fazemos o nosso melhor para que a app funcione sem interrupções e para que os teus dados estejam protegidos, mas não o podemos garantir a 100 %. A app pode evoluir: podem ser acrescentadas novas funções e alteradas outras.</p>

<h2>8. Responsabilidade</h2>
<p>Nos limites permitidos pela lei, o editor não pode ser responsabilizado por uma perda de valor de um vale de oferta (por exemplo, um vale expirado), nem por danos indiretos ligados à utilização da app. Nada nestes termos limita os direitos que a lei te confere enquanto consumidor.</p>

<h2>9. Propriedade</h2>
<p>O nome MemoGift, o logótipo e a própria app pertencem ao editor. Pedimos-te que não os copies nem reutilizes sem autorização.</p>

<h2>10. Alterações</h2>
<p>Estes termos podem mudar. A data no topo da página indica a última atualização; em caso de alteração importante, avisamos-te na app.</p>

<h2>11. Lei aplicável e contacto</h2>
<p>Estes termos regem-se pela lei francesa, sem te privar da proteção conferida pelas regras imperativas do país onde resides. Alguma questão? Escreve-nos: {MAIL}.</p>
""",
        },
        "support": {
            "title": "Suporte",
            "body": f"""
<p class="lead">Uma pergunta, um problema, uma ideia para melhorar o MemoGift? Escreve-nos — teremos todo o gosto em ajudar.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Support">Escrever para {EMAIL}</a></p>
<p>Para respondermos mais depressa, indica o modelo do teu telemóvel e, se possível, junta uma captura de ecrã.</p>

<h2>Perguntas frequentes</h2>
<details><summary>Em que idiomas está a app?</summary>
<p>Por agora, a app está disponível em inglês, francês, alemão, espanhol e italiano. Os nomes dos menus nesta página estão em inglês, como aparecem na app.</p></details>
<details><summary>Como adiciono um presente?</summary>
<p>Em «My gifts», toca no botão + em baixo, à direita. Só o nome é obrigatório; acrescenta a data de validade para receberes os lembretes. Podes anexar até 5 fotos ou PDF e ler o código do vale com a câmara.</p></details>
<details><summary>Quando vou receber os lembretes?</summary>
<p>1 mês, 1 semana e 1 dia antes da data de validade de cada presente. Verifica se as notificações estão autorizadas na app (Profile → Notifications) e nas definições do teu telemóvel.</p></details>
<details><summary>Esqueci-me da palavra-passe</summary>
<p>No ecrã de início de sessão, toca em «Forgot password?» e introduz o teu endereço de e-mail: vais receber uma ligação para escolheres uma nova.</p></details>
<details><summary>Não recebi o e-mail de confirmação</summary>
<p>Procura na pasta de spam ou de correio indesejado. Se não o encontrares, escreve-nos a partir do endereço que usaste para a tua conta.</p></details>
<details><summary>Como elimino a minha conta e os meus dados?</summary>
<p>Na app: Profile → Delete my account. Depois de duas confirmações, a tua conta, os teus presentes, desejos, ideias, fotos e PDF são apagados definitivamente. Também nos podes pedir por e-mail.</p></details>
<details><summary>Os meus dados estão seguros?</summary>
<p>Sim: cada utilizador só vê os seus próprios dados, os ficheiros ficam num espaço privado e tudo é cifrado durante a transferência. Sem publicidade, sem venda de dados. Detalhes na nossa <a href="../privacy/">política de privacidade</a>.</p></details>
""",
        },
        "confirmed": {
            "title": "Endereço de e-mail confirmado!",
            "text": "Obrigado! A tua conta MemoGift está ativa. Volta à app e inicia sessão com o teu endereço de e-mail e a tua palavra-passe.",
        },
        "privacy_hosting": """
<h2>Alojamento do site memogift.com</h2>
<p>O site está alojado pela IONOS (França / União Europeia). Como qualquer fornecedor de alojamento, a IONOS regista automaticamente alguns dados técnicos em cada visita (endereço IP, data e hora, página pedida, navegador) em ficheiros de registo, para garantir a segurança e o bom funcionamento do serviço. Estes registos são guardados durante um período limitado pelo fornecedor de alojamento e não são utilizados pelo MemoGift para te seguir nem para publicidade. O site não utiliza cookies, nem ferramentas de medição de audiência, nem rastreadores publicitários.</p>
""",
        "legal": {
            "title": "Informações legais",
            "body": f"""
<h2>Editor</h2>
<p>O site memogift.com e a app MemoGift são publicados por {PUBLISHER}, pessoa singular, a título não profissional.<br>Contacto: {MAIL}</p>
<p>Nos termos do artigo 6-III-2 da lei francesa n.º 2004-575, de 21 de junho de 2004 (LCEN), os dados pessoais do editor foram comunicados ao fornecedor de alojamento e não são publicados aqui.</p>
<h2>Diretor da publicação</h2>
<p>{PUBLISHER}</p>
<h2>Alojamento do site</h2>
<p>{HOST}</p>
<h2>Dados da app</h2>
<p>As contas e os dados da app (presentes, listas, fotos e PDF) estão alojados na Supabase. Os e-mails são enviados pela Brevo. Os detalhes constam da <a href="../privacy/">política de privacidade</a>.</p>
<h2>Propriedade intelectual</h2>
<p>O nome MemoGift, o logótipo e os conteúdos do site são propriedade do editor. As fontes DM Sans, Fraunces e Lato são utilizadas ao abrigo da licença SIL Open Font License 1.1.</p>
""",
        },
        "delete": {
            "title": "Eliminar a minha conta",
            "body": f"""
<p class="lead">Podes eliminar a tua conta MemoGift e todos os dados associados a qualquer momento, com ou sem a app.</p>
<h2>Na app</h2>
<p>Abre <strong>Profile → Delete my account</strong> e confirma duas vezes. A eliminação é imediata e definitiva.</p>
<h2>Sem a app</h2>
<p>Já não tens a app? Escreve para {MAIL} <strong>a partir do endereço de e-mail da tua conta MemoGift</strong>, com o assunto «Eliminar a minha conta». Eliminamos a conta e confirmamos-te no prazo máximo de um mês.</p>
<h2>O que é eliminado</h2>
<p>A tua conta (e-mail, nome próprio, apelido, preferências), os teus presentes, a tua lista de desejos, as tuas ideias, as fotos e os PDF anexados e o histórico dos lembretes por e-mail. Nada é guardado, exceto o que a lei nos obrigar a guardar.</p>
""",
        },
        "not_found": ("Página não encontrada", "Esta página não existe (ou já não existe)."),
        "store_alt": ("Descarregar na App Store", "Disponível no Google Play"),
        "play_label": "Abrir",
        "follow_us": "Segue-nos",
        "videos": {"title": "O MemoGift em 30 segundos", "bon-cadeau": "O vale de oferta esquecido", "caisse": "A fila na caixa"},
        "og": ("Cada presente conta", "Cartões de oferta, desejos e ideias,", "com lembretes antes de expirarem."),
    }
