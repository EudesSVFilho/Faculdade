# Semana 03: Diagrama Entidade-Relacionamento (DER)

Diagrama Entidade-Relacionamento da CCAR seguindo a notação Elmasri apresentada nos slides da disciplina (`SBD-Tópico2.pptx`, slides 37 a 45):

- Retângulos para tipos de entidade, losangos para relacionamentos e elipses para atributos (chave primária sublinhada).
- Elipse dupla para atributos multivalorados (`Telefone`) e elipse tracejada para atributo derivado (`ValorComissao`).
- Linha simples para participação parcial (`min = 0`) e linha dupla para participação total (`min >= 1`), com restrições estruturais `(min, max)` e papéis no auto-relacionamento `SUPERVISIONA`.

![DER da CCAR](./der-ccar-elmasri.svg)
