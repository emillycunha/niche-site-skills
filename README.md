# Da Validação ao Site no Ar

**Emilly Humphress** · [ehumphress.com](https://ehumphress.com/skill-pt/)

Antes de escrever 50 artigos, descubra quem vai te pagar. Este kit ajuda você a testar uma ideia, colocar o primeiro site no ar ou decidir onde investir em um site que já existe. A coach faz uma pergunta por vez.

[Baixar o kit em ZIP](https://github.com/emillycunha/niche-site-skills/releases/latest/download/emilly-skills.zip) · [Ver as novidades](https://github.com/emillycunha/niche-site-skills/releases) · [Abrir o prompt da coach](skills/niche-site-coach/Master-Prompt.txt)

## Comece em qualquer chat

Copie o [prompt da coach](skills/niche-site-coach/Master-Prompt.txt) para uma conversa nova e acrescente uma frase sobre o seu projeto. Por exemplo,

> fale comigo em português e faça uma pergunta de cada vez. quero criar um site sobre café especial. como descubro se alguém vai pagar?

Os arquivos estão em inglês. Você pode pedir as respostas em português. Se preferir o ZIP, extraia a pasta e abra `niche-site-coach/Master-Prompt.txt`.

## Instale pelo terminal

Se você usa um agente compatível com skills, abra o terminal na pasta do seu projeto. Com Node.js 22.20 ou mais recente, rode o comando abaixo e selecione seu agente se o instalador perguntar.

```sh
npx skills add emillycunha/niche-site-skills --skill "*"
```

Para instalar só a coach, use `npx skills add emillycunha/niche-site-skills --skill niche-site-coach`.

Abra uma conversa nova no projeto e envie esta mensagem.

> Use a skill niche-site-coach. Fale comigo em português e faça uma pergunta de cada vez.

## Escolha por onde começar

| Sua pergunta | Skill |
| --- | --- |
| Por onde começo? | [niche-site-coach](skills/niche-site-coach/SKILL.md) |
| Como retomo a conversa? | [project-context](skills/project-context/START-HERE.txt) |
| A ideia vale o investimento? | [validate-niche-idea](skills/validate-niche-idea/START-HERE.txt) |
| O que preciso para lançar? | [launch-niche-site](skills/launch-niche-site/START-HERE.txt) |
| Por que meu site perdeu tráfego ou receita? | [existing-site-audit](skills/existing-site-audit/START-HERE.txt) |
| O que merece minha próxima semana? | [growth-and-content-strategy](skills/growth-and-content-strategy/START-HERE.txt) |

[Veja todas as skills](skills/), a [planilha de 90 dias](skills/launch-niche-site/90-Day-Tracker.xlsx) e o [ciclo de trabalho](skills/niche-site-coach/The-Operating-Loop.png). Guarde seus registros e sua planilha preenchida em uma pasta privada fora da instalação.

## Receba avisos e atualize

No topo deste repositório, escolha **Watch → Custom → Releases** para receber avisos de novas versões.

Se instalou pelo terminal, confira as mudanças na mesma pasta do projeto. O primeiro comando verifica o que mudou. O segundo atualiza só as skills deste kit.

```sh
npx skills check --source emillycunha/niche-site-skills
npx skills update --source emillycunha/niche-site-skills
```

Para incluir skills novas, rode o comando de instalação do kit completo novamente. Salve suas edições pessoais antes de atualizar.

Se baixou o ZIP, [baixe a versão mais recente](https://github.com/emillycunha/niche-site-skills/releases/latest/download/emilly-skills.zip) e extraia em uma pasta nova. A cópia que você já baixou continua como estava. Para migrar para o terminal, faça uma cópia das pastas instaladas manualmente antes de escolher quais substituir.
