# 🚗 DESAFIO 1 - MODELAGEM DE DADOS VELOZCAR

## 📋 Descrição do Projeto

Este desafio implementa a modelagem completa de dados para o sistema da concessionária VelozCar, incluindo modelo conceitual, lógico e físico do banco de dados relacional.

## 🎯 Objetivo

Desenvolver um modelo de dados robusto e escalável para gerenciar todas as operações da concessionária VelozCar, incluindo clientes, funcionários, veículos, contratos de aluguel, pagamentos e manutenções.

## 🚀 Funcionalidades Implementadas

### ✅ Modelo Conceitual E-R
- **6 entidades principais** com relacionamentos bem definidos
- **Cardinalidades 1:N** para todos os relacionamentos
- **Atributos completos** para cada entidade
- **Diagrama visual** em Mermaid para fácil compreensão

### ✅ Modelo Lógico SQL
- **6 tabelas relacionais** com chaves primárias e estrangeiras
- **Restrições de integridade** (CHECK, UNIQUE, NOT NULL)
- **Índices otimizados** para consultas frequentes
- **Validações de negócio** implementadas

### ✅ Modelo Físico
- **Tipos de dados adequados** para cada campo
- **Constraints de validação** para CPF, email, datas
- **Índices de performance** em campos críticos
- **Comentários detalhados** sobre o modelo

## 📁 Arquivos do Projeto

```
Desafio 1/
├── modelo_conceitual_er.md        # Modelo conceitual E-R
├── diagrama_er_velozcar.md        # Diagrama visual E-R
├── modelo_logico_sql.sql         # Script SQL completo
└── README.md                     # Este arquivo
```

## 🏗️ Estrutura do Modelo

### Entidades Principais

#### 1. **CLIENTE**
- **PK**: cod_cliente (INT, AUTO_INCREMENT)
- **Atributos**: nome_completo, cpf, telefone, email, endereco, data_nascimento, cnh_numero, cnh_validade
- **Constraints**: CPF único, email único, CNH única, CNH válida

#### 2. **FUNCIONARIO**
- **PK**: cod_funcionario (INT, AUTO_INCREMENT)
- **Atributos**: nome_completo, cpf, telefone, email, cargo, salario, data_admissao, status_ativo
- **Constraints**: CPF único, email único, salário positivo

#### 3. **VEICULO**
- **PK**: cod_veiculo (INT, AUTO_INCREMENT)
- **Atributos**: placa, modelo, marca, ano_fabricacao, cor, quilometragem, valor_diaria, status_disponivel
- **Constraints**: Placa única, ano válido, valores positivos

#### 4. **CONTRATO_ALUGUEL**
- **PK**: cod_contrato (INT, AUTO_INCREMENT)
- **FK**: cod_cliente, cod_funcionario, cod_veiculo
- **Atributos**: data_inicio, data_fim, valor_total, status_contrato, observacoes, quilometragem_inicial, quilometragem_final
- **Constraints**: Data fim > data início, valor positivo, status válido

#### 5. **PAGAMENTO**
- **PK**: cod_pagamento (INT, AUTO_INCREMENT)
- **FK**: cod_contrato
- **Atributos**: valor_pago, data_pagamento, forma_pagamento, status_pagamento, numero_transacao, observacoes
- **Constraints**: Valor positivo, forma de pagamento válida, status válido

#### 6. **MANUTENCAO**
- **PK**: cod_manutencao (INT, AUTO_INCREMENT)
- **FK**: cod_veiculo, cod_funcionario
- **Atributos**: tipo_manutencao, data_manutencao, custo_manutencao, descricao_servico, quilometragem_manutencao, proxima_manutencao
- **Constraints**: Custo não negativo, quilometragem não negativa

## 🔗 Relacionamentos

### Relacionamentos 1:N (Um para Muitos)

1. **CLIENTE (1) ←→ (N) CONTRATO_ALUGUEL**
   - Um cliente pode ter vários contratos
   - Um contrato pertence a apenas um cliente

2. **FUNCIONARIO (1) ←→ (N) CONTRATO_ALUGUEL**
   - Um funcionário pode processar vários contratos
   - Um contrato é processado por apenas um funcionário

3. **VEICULO (1) ←→ (N) CONTRATO_ALUGUEL**
   - Um veículo pode ser alugado várias vezes
   - Um contrato envolve apenas um veículo

4. **CONTRATO_ALUGUEL (1) ←→ (N) PAGAMENTO**
   - Um contrato pode ter vários pagamentos
   - Um pagamento pertence a apenas um contrato

5. **VEICULO (1) ←→ (N) MANUTENCAO**
   - Um veículo pode ter várias manutenções
   - Uma manutenção é feita em apenas um veículo

6. **FUNCIONARIO (1) ←→ (N) MANUTENCAO**
   - Um funcionário pode realizar várias manutenções
   - Uma manutenção é realizada por apenas um funcionário

## 🛠️ Tecnologias Utilizadas

- **SQL**: Linguagem de consulta estruturada
- **MySQL**: Sistema de gerenciamento de banco de dados
- **Mermaid**: Diagramação de entidade-relacionamento
- **Markdown**: Documentação estruturada

## 📊 Características do Modelo

### Integridade Referencial
- **Chaves estrangeiras** com ON DELETE RESTRICT
- **Cascata** para pagamentos (ON DELETE CASCADE)
- **Validações** de negócio implementadas

### Performance
- **Índices** em campos frequentemente consultados
- **Chaves primárias** auto-incremento
- **Tipos de dados** otimizados

### Escalabilidade
- **Estrutura normalizada** (3FN)
- **Flexibilidade** para novos campos
- **Suporte** a grandes volumes de dados

## 🔍 Validações Implementadas

### Validações de Dados
- **CPF**: 14 caracteres obrigatórios
- **Email**: Formato válido obrigatório
- **CNH**: Validade futura obrigatória
- **Datas**: Coerência temporal
- **Valores**: Positivos obrigatórios

### Validações de Negócio
- **Status**: Valores válidos (ATIVO, FINALIZADO, CANCELADO)
- **Formas de pagamento**: Valores válidos
- **Anos**: Faixa válida (1990-atual)
- **Quilometragem**: Valores não negativos

## 📈 Benefícios do Modelo

### Para Desenvolvedores
- **Estrutura clara** e bem documentada
- **Constraints** que garantem qualidade dos dados
- **Índices** que otimizam consultas
- **Flexibilidade** para futuras expansões

### Para Gestão
- **Controle total** sobre operações da concessionária
- **Rastreabilidade** completa de transações
- **Relatórios** detalhados e precisos
- **Auditoria** de todas as operações

### Para Usuários
- **Interface intuitiva** baseada no modelo
- **Dados consistentes** e confiáveis
- **Performance** otimizada
- **Experiência** de usuário melhorada

## 🚀 Como Usar

### 1. Visualizar o Modelo Conceitual
```bash
# Abrir o arquivo modelo_conceitual_er.md
# Visualizar o diagrama E-R em diagrama_er_velozcar.md
```

### 2. Implementar o Modelo Lógico
```sql
-- Executar o script modelo_logico_sql.sql no MySQL
-- Criar o banco de dados e todas as tabelas
```

### 3. Validar a Implementação
```sql
-- Verificar estrutura das tabelas
SHOW TABLES;
DESCRIBE CLIENTE;
DESCRIBE FUNCIONARIO;
-- ... outras tabelas
```

## 📋 Checklist de Implementação

- [ ] Revisar modelo conceitual E-R
- [ ] Validar diagrama visual
- [ ] Executar script SQL no MySQL
- [ ] Verificar criação das tabelas
- [ ] Testar constraints e validações
- [ ] Validar índices criados
- [ ] Documentar alterações necessárias

## 🔮 Próximos Passos

1. **Implementar** o modelo em ambiente de desenvolvimento
2. **Testar** todas as funcionalidades
3. **Otimizar** performance baseada no uso real
4. **Expandir** com novas funcionalidades
5. **Migrar** para ambiente de produção

## 📚 Referências

- [MySQL Documentation](https://dev.mysql.com/doc/)
- [SQL Standards](https://www.iso.org/standard/76583.html)
- [Database Design Best Practices](https://www.oracle.com/database/)

## 👨‍💻 Autor

Luiz Ramalho

## 📄 Licença

Este projeto é destinado para uso educacional.

---

*Modelo de dados desenvolvido com foco em integridade, performance e escalabilidade para o sistema da concessionária VelozCar.*
