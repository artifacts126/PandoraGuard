import os
import re
from copy import deepcopy

from dynamiczk.source_and_victim_analysis.getting_variables_to_protect import get_vars_to_process_in_contract, \
    get_lhs_idf_name, get_function_code, \
    get_function_privacy_params, analyse_homo_encrp, check_caller_legitimacy
from dynamiczk.transform_zkay_for_consistency.code_transform import get_code, is_privacy_var
from zkay.utils.helpers import get_contract_names, read_file
from zkay.zkay_ast.ast import AssignmentStatement, IndexExpr, MeExpr, IdentifierExpr, ConstructorOrFunctionDefinition, \
    Mapping, AllExpr, AddressTypeName
from zkay.zkay_ast.process_ast import get_processed_ast
from slither import Slither

WS_PATTERN = r'[ \t\r\n\u000C]'
ID_PATTERN = r'[a-zA-Z\$_][a-zA-Z0-9\$_]*'
REVEAL_START_PATTERN = re.compile(f'(?:^|(?<=[^\\w]))reveal{WS_PATTERN}*(?=\\()')

def get_private_vars(zkay_ast):
    privacy_vars = []
    for c in zkay_ast.contracts:
        for var in c.state_variable_declarations:
            if is_privacy_var(var.annotated_type):
                privacy_vars.append(var.idf.name)
    return privacy_vars

def strip_uups(code: str):
    code = re.sub(f'(contract{WS_PATTERN}*{ID_PATTERN}){WS_PATTERN}*is{WS_PATTERN}*UUPSUpgradeable{WS_PATTERN}*({{)', r'\1 \2', code)
    code = re.sub(r'\nimport "node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";\n',r'\n',  code)
    code = re.sub(f'(function{WS_PATTERN}*initialize.*?public){WS_PATTERN}*initializer{WS_PATTERN}*({{)', r'\1 \2', code)
    return code

def handle_variables(all_vars_in_contract_to_handle, contract_has_final,
                     final_addr, private_vars_names, private_vars_in_initial_state,
                     zkay_ast, zkay_code, private_vars_slither, functions_slither):

    state_var_declaration = zkay_ast.contracts[0].state_variable_declarations

    temp_vars_in_contract_to_handle = deepcopy(all_vars_in_contract_to_handle)

    transactions_order = []

    length_of_old_set = 0
    while (len(all_vars_in_contract_to_handle) != 0) and (length_of_old_set != len(all_vars_in_contract_to_handle)):
        transactions_round = set()
        for id_name in all_vars_in_contract_to_handle:
            transaction_can_be_called_for_id = []

            for function_ast in zkay_ast.contracts[0].function_definitions:

                # prepare
                function_name = function_ast.idf.name
                if 'consistency' in function_name:
                    continue
                function_code = get_function_code(zkay_code, function_name)
                if not function_code:
                    continue

                if contract_has_final and (not check_caller_legitimacy(function_code, final_addr, final_addr)):
                    continue

                target_function_slither = None
                for f in functions_slither:
                    if f.name == function_name:
                        target_function_slither = f
                        break

                privacy_params = get_function_privacy_params(zkay_ast, function_name, function_code)

                for s in function_ast.body.statements:

                    id_can_be_written = False

                    if isinstance(s, AssignmentStatement):
                        lhs_id_name = get_lhs_idf_name(s.lhs)
                        if lhs_id_name == id_name:

                            # check if the id_name after written is in initial state
                            for p_var in private_vars_slither:
                                if p_var.name == id_name:
                                    context_dict = target_function_slither.context
                                    skip1 = False
                                    for s in function_ast.body.statements:
                                        if isinstance(s, AssignmentStatement):
                                            if (get_lhs_idf_name(s.lhs) == id_name) and (s.op == '') and (
                                                    id_name not in s.rhs.code()):
                                                skip1 = True

                                    skip2 = False
                                    for decl in state_var_declaration:
                                        if (decl.idf.name == id_name) and isinstance(
                                                decl.annotated_type.type_name, Mapping):
                                            skip2 = True

                                    for dep_var in context_dict['DATA_DEPENDENCY'][p_var]:
                                        if skip1 and skip2 and (dep_var.name == id_name):
                                            continue
                                        if 'TMP' not in dep_var.name and 'REF' not in dep_var.name:
                                            if dep_var.name in private_vars_names or dep_var.name in privacy_params:
                                                if dep_var.name not in private_vars_in_initial_state:
                                                    id_can_be_written = True
                                                    break
                                    break


                    if id_can_be_written:
                        transaction_can_be_called_for_id.append(function_name)

            if len(transaction_can_be_called_for_id) > 0:
                private_vars_in_initial_state.remove(id_name)
                temp_vars_in_contract_to_handle.remove(id_name)
                transactions_round.add(transaction_can_be_called_for_id[0])

        if len(transactions_round) > 0:
            transactions_order.append(transactions_round)
        length_of_old_set = len(all_vars_in_contract_to_handle)
        all_vars_in_contract_to_handle = deepcopy(temp_vars_in_contract_to_handle)


    transactions_order_waiting = []
    while len(all_vars_in_contract_to_handle) > 0:
        for id_name in all_vars_in_contract_to_handle:

            id_can_be_written = False

            for function_ast in zkay_ast.contracts[0].function_definitions:

                # prepare
                function_name = function_ast.idf.name
                if 'consistency' in function_name:
                    continue
                function_code = get_function_code(zkay_code, function_name)
                if not function_code:
                    continue

                homo_target, reveal_vars_in_homo_right, rhs_start_with_reveal = analyse_homo_encrp(id_name, function_ast)
                if homo_target:
                    for s in function_ast.body.statements:
                        if isinstance(s, AssignmentStatement):
                            lhs_id_name = get_lhs_idf_name(s.lhs)
                            if (lhs_id_name == id_name) and (id_name in s.lhs.code()):
                                id_can_be_written = True
                                break
                else:
                    for s in function_ast.body.statements:
                        if isinstance(s, AssignmentStatement):
                            lhs_id_name = get_lhs_idf_name(s.lhs)
                            if function_name in transactions_order_waiting and (lhs_id_name == id_name):
                                id_can_be_written = True
                                break

                if id_can_be_written:
                    if function_name not in transactions_order_waiting:
                        transactions_order_waiting.append(function_name)
                    temp_vars_in_contract_to_handle.remove(id_name)
                    break

        all_vars_in_contract_to_handle = deepcopy(temp_vars_in_contract_to_handle)

    return transactions_order, transactions_order_waiting

def recommended_transaction_order(file_zkay, output_file):
    zkay_code = read_file(file_zkay)
    zkay_ast = get_processed_ast(zkay_code)

    private_vars_names = get_private_vars(zkay_ast)
    private_vars_in_initial_state = set(deepcopy(private_vars_names))

    # prepare slither data dependency
    original_sol_file = os.path.join(os.path.dirname(file_zkay), 'compiled_original/contract.sol')
    original_code = read_file(original_sol_file)
    temp_original_file = 'temp_contract.sol'
    with open(temp_original_file, 'w') as f:
        original_code = strip_uups(original_code)
        f.write(original_code)

    slither = Slither(temp_original_file)
    contract_name = get_contract_names(temp_original_file)[0]
    os.remove(temp_original_file)

    contracts = slither.get_contract_from_name(contract_name)
    assert len(contracts) == 1
    contract = contracts[0]
    functions_slither = contract.functions

    private_vars_slither = set()
    for private_var in private_vars_names:
        p_var = contract.get_state_variable_from_name(private_var)
        private_vars_slither.add(p_var)

    # judge whether the contract has final address
    final_addr = None

    for state in zkay_ast.contracts[0].state_variable_declarations:
        if state.is_final and isinstance(state.annotated_type.type_name, AddressTypeName):
            final_addr = state.idf.name

    vars_to_handle_in_each_func, all_own_vars_self_is_final, all_own_vars_self_is_not_final, all_own_vars_without_final,\
        num_of_situations_self_is_final, num_of_situations_self_is_not_final, num_of_situations_without_final\
            = get_vars_to_process_in_contract(zkay_ast, zkay_code, functions_slither, private_vars_names,
                                    private_vars_in_initial_state, private_vars_slither)

    with open(output_file, 'a') as f:
        f.write('\n\n###########    contract name :  ' + contract_name + '     ############')
    all_vars_in_contract_to_handle = {}

    for f in vars_to_handle_in_each_func:
        #print('function_name: ', f)
        for process_case in vars_to_handle_in_each_func[f]:

            if process_case not in all_vars_in_contract_to_handle:
                if 'situations' in process_case:
                    all_vars_in_contract_to_handle[process_case] = 0
                else:
                    all_vars_in_contract_to_handle[process_case] = set()

            if 'situations' in process_case:
                all_vars_in_contract_to_handle[process_case] += vars_to_handle_in_each_func[f][process_case]
            else:
                all_vars_in_contract_to_handle[process_case] |= vars_to_handle_in_each_func[f][process_case]

            # if process_case == 'vars_to_process_self_is_final':
            #     print('When one has a final address, variables that need to be handled include : ', vars_to_handle_in_each_func[f][process_case])
            # if process_case == 'vars_to_process_self_is_not_final':
            #     print('When one has not a final address, variables that need to be handled include : ', vars_to_handle_in_each_func[f][process_case])
            # if process_case == 'vars_to_process_without_final':
            #     print('When there is no final address, variables that need to be handled include : ', vars_to_handle_in_each_func[f][process_case])

    # output analyze results

    caller_self_is_final = ''
    caller_self_is_not_final = ''
    caller_without_final = ''

    for process_case in all_vars_in_contract_to_handle:

        vars = all_vars_in_contract_to_handle[process_case]

        if process_case == 'vars_to_process_self_is_final':
            order, order_waiting = handle_variables(vars, True,
                                     final_addr, private_vars_names, set(deepcopy(private_vars_names)),
                                     zkay_ast, zkay_code, private_vars_slither, functions_slither)
            if len(caller_self_is_final) == 0:
                caller_self_is_final = '\n\tthe variables that need to be handled include : ' + str(vars)
            else:
                caller_self_is_final += '\n\tthe variables that need to be handled include : ' + str(vars)
            if len(order) > 0:
                caller_self_is_final += '\n\tthe recommended order of transactions is : ' + str(order)
            if len(order_waiting) > 0:
                caller_self_is_final += '\n\tthe recommended transactions for someone to call is : ' + str(order_waiting)

        if process_case == 'own_vars_in_risk_self_is_final':
            if len(caller_self_is_final) == 0:
                caller_self_is_final = ('\n\tthe own variables include : ' + str(all_own_vars_self_is_final) + '\n\tthe variables at risk include : ' + str(vars)
                                        + '\n\tnumber of risk situations : ' + str(num_of_situations_self_is_final))
            else:
                caller_self_is_final = ('\n\tthe own variables include : ' + str(all_own_vars_self_is_final) + '\n\tthe variables at risk include : ' + str(vars)
                                        + '\n\tnumber of risk situations : ' + str(num_of_situations_self_is_final) + caller_self_is_final)

        if process_case == 'vars_to_process_self_is_not_final':
            order, order_waiting = handle_variables(vars, True,
                                     None, private_vars_names, set(deepcopy(private_vars_names)),
                                     zkay_ast, zkay_code, private_vars_slither, functions_slither)

            if len(caller_self_is_not_final) == 0:
                caller_self_is_not_final = '\n\tthe variables that need to be handled include : ' + str(vars)
            else:
                caller_self_is_not_final += '\n\tthe variables that need to be handled include : ' + str(vars)
            if len(order) > 0:
                caller_self_is_not_final += '\n\tthe recommended order of transactions is : ' + str(order)
            if len(order_waiting) > 0:
                caller_self_is_not_final += '\n\tthe recommended transactions for someone to call is : ' + str(order_waiting)

        if process_case == 'own_vars_in_risk_self_is_not_final':
            if len(caller_self_is_not_final) == 0:
                caller_self_is_not_final = ('\n\tthe own variables include : ' + str(all_own_vars_self_is_not_final) + '\n\tthe variables at risk include : ' + str(vars)
                                            + '\n\tnumber of risk situations : ' + str(num_of_situations_self_is_not_final))
            else:
                caller_self_is_not_final = ('\n\tthe own variables include : ' + str(all_own_vars_self_is_not_final) + '\n\tthe variables at risk include : ' + str(vars)
                                            + '\n\tnumber of risk situations : ' + str(num_of_situations_self_is_not_final) + caller_self_is_not_final)

        if process_case == 'vars_to_process_without_final':
            order, order_waiting = handle_variables(vars, False,
                                     None, private_vars_names, set(deepcopy(private_vars_names)),
                                     zkay_ast, zkay_code, private_vars_slither, functions_slither)
            if len(caller_without_final) == 0:
                caller_without_final = '\n\tthe variables that need to be handled include : ' + str(vars)
            else:
                caller_without_final += '\n\tthe variables that need to be handled include : ' + str(vars)
            if len(order) > 0:
                caller_without_final += '\n\tthe recommended order of transactions is : ' + str(order)
            if len(order_waiting) > 0:
                caller_without_final += '\n\tthe recommended transactions for someone to call is : ' + str(order_waiting)

        if process_case == 'own_vars_in_risk_without_final':
            if len(caller_without_final) == 0:
                caller_without_final = ('\n\tthe own variables include : ' + str(all_own_vars_without_final) + '\n\tthe variables at risk include : ' + str(vars)
                                        + '\n\tnumber of risk situations : ' + str(num_of_situations_without_final))
            else:
                caller_without_final = ('\n\tthe own variables include : ' + str(all_own_vars_without_final) + '\n\tthe variables at risk include : ' + str(vars)
                                        + '\n\tnumber of risk situations : ' + str(num_of_situations_without_final) + caller_without_final)

        # if len(order) > 0:
        #     print(', and the recommended order of transactions is : ', order)
        # if len(order_waiting) > 0:
        #     print(', and the recommended transactions for someone to call is : ', order_waiting)
    with open(output_file, 'a') as f:
        if len(caller_self_is_final) > 0:
            f.write('\nWhen one has a final address,')
            f.write(caller_self_is_final)
        if len(caller_self_is_not_final) > 0:
            f.write('\nWhen one has not a final address,')
            f.write(caller_self_is_not_final)
        if len(caller_without_final) > 0:
            f.write('\nWhen there is no final address,')
            f.write(caller_without_final)

if __name__ == '__main__':

    output_file = 'result.txt'
    open(output_file, 'w').close()

    apps = ['index-funds', 'inheritance', 'inner-product', 'member-card', 'oblivious-transfer', 'reviews',
            'shared-prod', 'token', 'voting', 'weighted-lottery', 'zether-confidential', 'zether-large']

    # app = 'reviews'
    # file_dir = os.path.realpath(os.path.dirname(__file__))
    # file_zkay = os.path.join(os.path.dirname(file_dir), f'test/eval_dynamiczk_sp2022/examples/{app}/{app}.zkay')
    # recommended_transaction_order(file_zkay, output_file)

    for app in apps:
        file_dir = os.path.realpath(os.path.dirname(__file__))
        file_zkay = os.path.join(os.path.dirname(file_dir), f'test/eval_dynamiczk_sp2022/examples/{app}/{app}.zkay')
        recommended_transaction_order(file_zkay, output_file)

    file_dir = os.path.realpath(os.path.dirname(__file__))
    swc_file_zkay = os.path.join(os.path.dirname(file_dir), f'test/eval_dynamiczk_SWC136/examples/swc-136/Odd_Even.zkay')
    recommended_transaction_order(swc_file_zkay, output_file)