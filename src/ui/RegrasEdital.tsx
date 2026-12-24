// Resumo das regras do Edital 01/2026 com a 1ª (09/11) e a 2ª (23/11) retificações. Conferido em 27/11/2026.
export function RegrasEdital() {
  return (
    <div className="prazos">
      <h3>Regras atualizadas do edital</h3>
      <p className="muted">
        Com as retificações de 09/11 e 23/11/2026, conferidas em 27/11/2026. Confirme sempre na{' '}
        <a href="https://conhecimento.fgv.br/concursos/psabdi" target="_blank" rel="noreferrer">página da FGV</a>.
      </p>

      <details className="semana">
        <summary>Reaplicação em 21/02/2027</summary>
        <ul className="lista">
          <li>Domingo, das 13h30 às 17h, on-line. A prova de 20/12/2026 foi desconsiderada.</li>
          <li>Convocados: quem fez o check-in na plataforma até 18/12 às 18h.</li>
          <li>O edital de convocação ainda vai sair e pode mudar orientações e cronograma.</li>
        </ul>
      </details>

      <details className="semana">
        <summary>Aprovação na prova</summary>
        <ul className="lista">
          <li>Mínimo de 12,5 dos 25 pontos, sem zerar nenhuma área (item 9.5).</li>
          <li>Gerais e Institucionais valem 0,3 por questão. Específicos vale 0,65.</li>
        </ul>
      </details>

      <details className="semana">
        <summary>Computador e internet (item 10.3.1.1)</summary>
        <ul className="lista">
          <li>Computador de mesa ou notebook com Windows 10 ou superior, ou macOS 14 ou superior.</li>
          <li>Google Chrome versão 156 ou superior, processador dual-core, 8 GB de RAM e 10 GB livres.</li>
          <li>Um único monitor, webcam, microfone e internet de 10 mega ou superior. Celular e tablet são proibidos.</li>
          <li>Há teste obrigatório com o mesmo equipamento e conexão. O período sai em comunicado.</li>
        </ul>
      </details>

      <details className="semana">
        <summary>No dia da prova: o que elimina</summary>
        <ul className="lista">
          <li>Queda da conexão de internet, por qualquer motivo. Não há retorno (itens 10.3.4 e 10.17, l).</li>
          <li>Sair do campo de visão da câmera, em qualquer hipótese (item 10.12).</li>
          <li>Recusar a mostrar o ambiente, inclusive entorno, mesa e parte de baixo da mesa (itens 10.7.1 e 10.17, k).</li>
          <li>Permitidos: água e comida em recipiente transparente e rascunho em branco, mostrados à câmera antes (item 10.15.1).</li>
          <li>Prova em ambiente reservado, sem a presença de outras pessoas (item 10.1).</li>
        </ul>
      </details>

      <details className="semana">
        <summary>Currículo, títulos e experiência</summary>
        <ul className="lista">
          <li>Envio pelo site da FGV, prazo prorrogado até 05/01/2027 às 16h.</li>
          <li>Currículo no modelo do Anexo IV: quem não envia é eliminado (item 12.3.1).</li>
          <li>Títulos: PDF, JPG ou JPEG de até 5 MB, frente e verso, até 5 arquivos por alínea. Sem acréscimos depois da entrega.</li>
          <li>Certificação profissional: 0,5 cada, até 2 pontos. Precisa ser obtida por exame ou avaliação, estar válida no envio e ter relação com o perfil. Certificado de curso ou evento não vale (item 11.13).</li>
          <li>Experiência na área: 0,5 por ano completo, até 4 anos (item 11.12).</li>
        </ul>
      </details>

      <details className="semana">
        <summary>Como comprovar experiência (item 15.5.2)</summary>
        <ul className="lista">
          <li>CLT: carteira (identificação e contrato) ou extrato digital, mais declaração do empregador com as atividades.</li>
          <li>Servidor ou empregado público: certidão ou declaração do órgão, com período e atividades.</li>
          <li>Prestação de serviços: contrato mais declaração do contratante, com período e atividades.</li>
          <li>Autônomo: notas fiscais ou RPA mais declaração de quem contratou, com período e atividades.</li>
          <li>Sócio ou administrador: contrato social ou certidão da Junta Comercial mais declaração própria, com período e atividades.</li>
        </ul>
      </details>

      <details className="semana">
        <summary>Outras mudanças das retificações</summary>
        <ul className="lista">
          <li>Contrato de experiência de até 90 dias (item 1.4.1). Enquadramento no Nível 2, padrão 6 (item 3.4.1).</li>
          <li>Validade de 2 anos, prorrogável por igual período, sem a referência à homologação como início (item 1.2).</li>
          <li>Convocação para entrevista segue a soma da prova com os títulos (item 12.2.1.1). Pode haver convocação suplementar (item 12.2.3).</li>
          <li>Vagas reservadas: há lista de espera para a entrevista (item 12.2.2). Mudou a documentação de candidatos indígenas (itens 7.25.1 e 7.30).</li>
          <li>Recurso contra o gabarito não pode identificar o candidato no texto (item 14.3.9). Resultado final sai no Diário Oficial (item 15.1).</li>
          <li>Tempo extra só por falha da plataforma ou de sistemas da FGV (item 10.13.1).</li>
          <li>Outros perfis: mudou a formação exigida em Contabilidade, Infraestrutura e Gestão de Pessoas, e Produtividade Industrial ganhou um tópico. O programa de Comunicação e Marketing não mudou.</li>
        </ul>
      </details>
    </div>
  )
}
