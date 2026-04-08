from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.clock import Clock
from kivy.graphics import Line, Color
from kivy.uix.widget import Widget
from kivy.uix.gridlayout import GridLayout
from kivymd.uix.button import MDFlatButton
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.dialog import MDDialog
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.textfield import MDTextField
from kivymd.app import MDApp
from kivy.lang import Builder
from textwrap import wrap
from kivy.uix.image import Image
from kivy.core.clipboard import Clipboard
import sympy

from kivy.core.window import Window

w = Window.width
h = Window.height
#markup: True
#'[color=000000]f[/color]'

box = FloatLayout()

d_ans = {}
c_ans = {}
c_label = []
c_sopr = {}
#0 - точка, 1 - отрезок, 2 - окружность
c_check = [[], ['k1', 'k2', 'k3', 'a1', 'a2', 'l'], ['center', 'r']]
d_check = [['x', 'y'], ['k', 'b', 'x1', 'y1', 'x2', 'y2', 'l'], ['center_x', 'center_y', 'r']]
d_label = []
d1_self = 0
c1_self = 0
d_name = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'а', 'б', 'в', 'г', 'д', 'е', 'ё', 'ж', 'з', 'и', 'й', 'к', 'л', 'м', 'н', 'о', 'п', 'р', 'с', 'т', 'у', 'ф', 'х', 'ц', 'ч', 'ш', 'щ', 'ь', 'ы', 'ъ', 'э', 'ю', 'я', 'А', 'Б', 'В', 'Г', 'Д', 'Е', 'Ё', 'Ж', 'З', 'И', 'Й', 'К', 'Л', 'М', 'Н', 'О', 'П', 'Р', 'С', 'Т', 'У', 'Ф', 'Х', 'Ц', 'Ч', 'Ш', 'Щ', 'Ь', 'Ы', 'Ъ', 'Э', 'Ю', 'Я', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
c_name = ['a', 'b', 'c', 'd', 'e', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'G', 'H', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'а', 'б', 'в', 'г', 'д', 'е', 'ё', 'ж', 'з', 'и', 'й', 'к', 'л', 'м', 'н', 'о', 'п', 'р', 'с', 'т', 'у', 'ф', 'х', 'ц', 'ч', 'ш', 'щ', 'ь', 'ы', 'ъ', 'э', 'ю', 'я', 'А', 'Б', 'В', 'Г', 'Д', 'Е', 'Ё', 'Ж', 'З', 'И', 'Й', 'К', 'Л', 'М', 'Н', 'О', 'П', 'Р', 'С', 'Т', 'У', 'Ф', 'Х', 'Ц', 'Ч', 'Ш', 'Щ', 'Ь', 'Ы', 'Ъ', 'Э', 'Ю', 'Я', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
a = 0
c_a = 0
col = 15

used_del = False

def global_update():
    for i in c_ans:
        for j in range(len(c_ans[i]) - 1):
            c_ans[i][j] = c_wolfram(c_ans[i][j])

    f = open('c_clear.txt', 'w+')
    f.write(str(len(c_ans)) + '\n')
    for i in c_ans:
        f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
    f.close()

    c_label.clear()

    for i in c_ans:
        if len(c_ans[i]) == 3:
            s_c_label = '(' + c_ans[i][0] + ',' + c_ans[i][1] + ')'
            c_label.append([i, s_c_label])
        else:
            s_c_label = c_ans[i][0]
            c_label.append([i, s_c_label])

    for i in range(min(14, len(c_label))):
        s1 = c_label[i + c_a * (col - 1)][1]
        if len(s1) >= 20:
            s1 = '...'
        c_new_val(c_label[i + c_a * (col - 1)][0], s1, i + 1)

f_mas = []

def f_check(s):
    ggg = ['*', '-', '/', '+', '^', 'f', '(']
    if s.count('f(') == 0:
        return [-1, -1]
    i = s.rfind('f(')
    count = 1
    j = i + 2
    while count != 0:
        if s[j] == '(':
            count += 1
        if s[j] == ')':
            count -= 1
        j += 1
    # print(s, i, j - 1, 'check')
    return [i, j - 1]

def f_name(s):
    ans = []

    ggg = ['(', ')', '+', '-', '*', '/', '^', '[', ']']
    i = 0
    while i < len(s):
        if (i == 0 and (not s[i] in ggg)) or (s[i - 1] in ggg and (not s[i] in ggg)):
            ans_s = s[i]
            i += 1
            while i < len(s) and not s[i] in ggg:
                ans_s += s[i]
                i += 1
            if ans_s != 'f':
                ans.append(ans_s)
            else:
                count = 1
                i += 1
                ans_s = 'f['
                while count != 0:
                    if s[i] == '[':
                        count += 1
                    if s[i] == ']':
                        count -= 1
                    ans_s += s[i]
                    i += 1
                i -= 1
                ans.append(ans_s)
        i += 1

    # print(ans, s, 'name')
    return ans

def sopr_update(s):
    ggg = ['(', ')', '+', '-', '*', '/', '^']
    s = s.replace('I', '(I)')
    fff = f_name(s)
    for i in range(len(fff)):
        if len(fff[i]) >= 2 and fff[i][0] == 'f' and fff[i][1] == '[':
            f_mas.append(fff[i][1:])
            s = s.replace(fff[i], 'f_mas{' + str(len(f_mas) - 1) + '}')
    # print(fff, f_mas, 'sopr_1')
    for i1 in fff:
        if len(i1) == 1 or (i1[0] != 'f' or i1[1] != '['):
            s1 = i1
            s2 = 'f[' + i1 + ']'
            k = -1
            while k + len(s1) < len(s):
                k += 1
                if s[k:k + len(s1)] == s1:
                    if (k == 0 or s[k - 1] in ggg) and (k + len(s1) == len(s) or s[k + len(s1)] in ggg):
                        s = s[:k] + s2 + s[k + len(s1):]
                        k = -1
        # print(s, i1, 'rrr')

    # print(s, 'ggg')
    '''
    if True:
        s1 = '(I)'
        s2 = '[-I]'
        k = -1
        while k + len(s1) < len(s):
            k += 1
            if s[k:k + len(s1)] == s1:
                if (k == 0 or s[k - 1] in ggg) and (k + len(s1) == len(s) or s[k + len(s1)] in ggg):
                    s = s[:k] + s2 + s[k + len(s1):]
                    k = -1
    '''

    # print(s, 'ggg')
    return s

def f_update(s):
    i = 0
    while i < len(s) - 1:
        if s[i] == 'f' and s[i + 1] == '(':
            s = s[:i] + '(' + s[i:]
            i += 3
            j = i
            count = 1
            while count != 0:
                if s[j] == '(':
                    count += 1
                if s[j] == ')':
                    count -= 1
                j += 1
            s = s[:j] + ')' + s[j:]
            i -= 1
        i += 1
    # print(s)
    while True:
        aaa = f_check(s)
        if aaa == [-1, -1]:
            return s
        # s[aaa[0]:aaa[1] + 1] = sopr_update(s[aaa[0] + 2:aaa[1]])
        s = s[:aaa[0]] + sopr_update(s[aaa[0] + 2:aaa[1]]) + s[aaa[1] + 1:]
        # print(s, 'ggg')

def update(s):
    global f_mas
    f_mas = []
    s = f_update(s)

    # print(f_mas, s, 'ttt')
    while s.count('f_mas') > 0:
        for i in range(len(f_mas)):
            s = s.replace('f_mas{' + str(i) + '}', f_mas[i])

    s = s.replace('[', '(')
    s = s.replace(']', ')')
    for i in c_sopr:
        s = s.replace('f(' + i + ')', '(' + c_sopr[i] + ')')
    return final_update(s)

def final_update(s):
    i = 0
    #print(s, 'final')
    while i < len(s) - 1:
        if s[i] == 'f' and s[i + 1] == '(':
            final_i = i
            i += 2
            count = 1
            final_flag = True
            while count != 0:
                if s[i] == '(':
                    count += 1
                if s[i] == ')':
                    count -= 1
                if s[i] != 'I':
                    if (s[i] >= 'a' and s[i] <= 'z') or (s[i] >= 'A' and s[i] <= 'Z') or (s[i] >= 'а' and s[i] <= 'я') or (s[i] >= 'А' and s[i] <= 'Я'):
                        final_flag = False
                i += 1
            i -= 1
            #print(s, final_i, i, final_flag, 'ggg')
            if final_flag:
                #print(s[:final_i], s[final_i + 1:i + 1].replace('I', '(-I)'), s[i + 1:])
                s = s[:final_i] + s[final_i + 1:i + 1].replace('I', '(-I)') + s[i + 1:]
        i += 1
    return s




def wolfram(s):
    #s = update(s)
    #s = s.replace('i', 'I')
    while s.count('sqrt(') > 0:
        s1 = s[:s.index('sqrt(')]
        count = 0
        ii = -1
        for i in range(s.index('sqrt(') + 4, len(s)):
            if s[i] == '(':
                count += 1
            if s[i] == ')':
                count -= 1
            if count == 0:
                ii = i
                break
        s1 += '(('
        s1 += s[s.index('sqrt(') + 5:ii]
        s1 += ')**0.5)'
        s1 += s[ii + 1:]
        s = s1

    mass = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    i = 0
    while i != len(s):
        if s[i] == '.':
            #print(i, s)
            j = i - 1
            k = i + 1
            while s[j] in mass:
                j -= 1
                if j == -1:
                    break
            while s[k] in mass:
                k += 1
                if k == len(s):
                    break
            j += 1
            k -= 1
            #print(s[j:k + 1])
            #print(int(s[j:i]) * (10 ** (k - i)) + int(s[i + 1: k + 1]), 10 ** (k - i))
            s1 = str(int(s[j:i]) * (10 ** (k - i)) + int(s[i + 1: k + 1]))
            s2 = str(10 ** (k - i))
            s3 = s.replace(s[j:k + 1], '@(' + s1 + ',' + s2 + ')')
            if s != s3:
                s = s3
                #print(s)
                i = -1
        i += 1
    #print(s, 'ggg')

    s = s.replace('@', 'Rational')
    s = str(sympy.factor(s))
    s = s.replace('Rational', '@')

    ans = []

    mas2 = ['-', '+', '*', '/', '**', '^', ' ', '(', ')', ',', '.', '[', ']', '@', '#']
    i = 0
    while i < len(s):
        if (i != 0 and (not s[i] in mas2) and (not s[i] in mass) and (s[i - 1] in mas2)) or (i == 0 and (not s[i] in mas2) and (not s[i] in mass)):
            j = i
            while not s[j] in mas2:
                j += 1
                if j == len(s):
                    break
            j -= 1
            #print(s[i:j + 1], 'hhh')
            ggg = s[i:j + 1]
            if ggg != '#':
                ans.append(sympy.Symbol(ggg))
                s = s.replace(ggg, '#[' + str(len(ans) - 1) + ']')
                i = 0
        i += 1
    #print(s)
    s = s.replace('@', 'sympy.Rational')
    s = s.replace('#', 'ans')
    try:
        s = str(sympy.powdenest(eval(s), force = True))
    except:
        pass


    s = s.replace('sympy.Rational', 'Rational')

    for i in range(len(ans)):
        s = s.replace('ans[' + str(i) + ']', str(ans[i]))

    s = str(sympy.simplify(s))
    s = str(sympy.factor(s))
    s = s.replace('I', 'i')
    return s.replace(' ', '')

def c_wolfram(s):
    s = s.replace(' ', '')
    s = s.replace('i', 'I')
    s = update(s)
    #print(s, '    fffff')
    while s.count('sqrt(') > 0:
        s1 = s[:s.index('sqrt(')]
        count = 0
        ii = -1
        for i in range(s.index('sqrt(') + 4, len(s)):
            if s[i] == '(':
                count += 1
            if s[i] == ')':
                count -= 1
            if count == 0:
                ii = i
                break
        s1 += '(('
        s1 += s[s.index('sqrt(') + 5:ii]
        s1 += ')**0.5)'
        s1 += s[ii + 1:]
        s = s1

    mass = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    i = 0
    while i != len(s):
        if s[i] == '.':
            # print(i, s)
            j = i - 1
            k = i + 1
            while s[j] in mass:
                j -= 1
                if j == -1:
                    break
            while s[k] in mass:
                k += 1
                if k == len(s):
                    break
            j += 1
            k -= 1
            # print(s[j:k + 1])
            # print(int(s[j:i]) * (10 ** (k - i)) + int(s[i + 1: k + 1]), 10 ** (k - i))
            s1 = str(int(s[j:i]) * (10 ** (k - i)) + int(s[i + 1: k + 1]))
            s2 = str(10 ** (k - i))
            s3 = s.replace(s[j:k + 1], '@(' + s1 + ',' + s2 + ')')
            if s != s3:
                s = s3
                # print(s)
                i = -1
        i += 1
    # print(s, 'ggg')

    s = s.replace('@', 'Rational')
    s = str(sympy.factor(s))
    s = s.replace('Rational', '@')

    ans = []

    mas2 = ['-', '+', '*', '/', '**', '^', ' ', '(', ')', ',', '.', '[', ']', '@', '#']
    i = 0
    while i < len(s):
        if (i != 0 and (not s[i] in mas2) and (not s[i] in mass) and (s[i - 1] in mas2)) or (
                i == 0 and (not s[i] in mas2) and (not s[i] in mass)):
            j = i
            while not s[j] in mas2:
                j += 1
                if j == len(s):
                    break
            j -= 1
            # print(s[i:j + 1], 'hhh')
            ggg = s[i:j + 1]
            if ggg != '#':
                ans.append(sympy.Symbol(ggg))
                s = s.replace(ggg, '#[' + str(len(ans) - 1) + ']')
                i = 0
        i += 1
    # print(s)
    s = s.replace('@', 'sympy.Rational')
    s = s.replace('#', 'ans')
    try:
        s = str(sympy.powdenest(eval(s), force=True))
    except:
        pass

    s = s.replace('sympy.Rational', 'Rational')

    for i in range(len(ans)):
        s = s.replace('ans[' + str(i) + ']', str(ans[i]))

    s = str(sympy.simplify(s))
    s = str(sympy.factor(s))
    s = s.replace('I', 'i')
    s = s.replace(' ', '')








    s = s.replace('i', 'I')
    s = update(s)
    # print(s, '    fffff')
    while s.count('sqrt(') > 0:
        s1 = s[:s.index('sqrt(')]
        count = 0
        ii = -1
        for i in range(s.index('sqrt(') + 4, len(s)):
            if s[i] == '(':
                count += 1
            if s[i] == ')':
                count -= 1
            if count == 0:
                ii = i
                break
        s1 += '(('
        s1 += s[s.index('sqrt(') + 5:ii]
        s1 += ')**0.5)'
        s1 += s[ii + 1:]
        s = s1

    mass = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    i = 0
    while i != len(s):
        if s[i] == '.':
            # print(i, s)
            j = i - 1
            k = i + 1
            while s[j] in mass:
                j -= 1
                if j == -1:
                    break
            while s[k] in mass:
                k += 1
                if k == len(s):
                    break
            j += 1
            k -= 1
            # print(s[j:k + 1])
            # print(int(s[j:i]) * (10 ** (k - i)) + int(s[i + 1: k + 1]), 10 ** (k - i))
            s1 = str(int(s[j:i]) * (10 ** (k - i)) + int(s[i + 1: k + 1]))
            s2 = str(10 ** (k - i))
            s3 = s.replace(s[j:k + 1], '@(' + s1 + ',' + s2 + ')')
            if s != s3:
                s = s3
                # print(s)
                i = -1
        i += 1
    # print(s, 'ggg')

    s = s.replace('@', 'Rational')
    s = str(sympy.factor(s))
    s = s.replace('Rational', '@')

    ans = []

    mas2 = ['-', '+', '*', '/', '**', '^', ' ', '(', ')', ',', '.', '[', ']', '@', '#']
    i = 0
    while i < len(s):
        if (i != 0 and (not s[i] in mas2) and (not s[i] in mass) and (s[i - 1] in mas2)) or (
                i == 0 and (not s[i] in mas2) and (not s[i] in mass)):
            j = i
            while not s[j] in mas2:
                j += 1
                if j == len(s):
                    break
            j -= 1
            # print(s[i:j + 1], 'hhh')
            ggg = s[i:j + 1]
            if ggg != '#':
                ans.append(sympy.Symbol(ggg))
                s = s.replace(ggg, '#[' + str(len(ans) - 1) + ']')
                i = 0
        i += 1
    # print(s)
    s = s.replace('@', 'sympy.Rational')
    s = s.replace('#', 'ans')
    try:
        s = str(sympy.powdenest(eval(s), force=True))
    except:
        pass

    s = s.replace('sympy.Rational', 'Rational')

    for i in range(len(ans)):
        s = s.replace('ans[' + str(i) + ']', str(ans[i]))

    s = str(sympy.simplify(s))
    s = str(sympy.factor(s))
    s = s.replace('I', 'i')
    s = s.replace(' ', '')

    return s

def another_input(mass):
    print(mass)
    for i in range(len(mass)):
        s = ''
        for j in range(len(mass[i])):
            if mass[i][j] != ' ':
                s += mass[i][j]
        mass[i] = s
    ans = mass.copy()

    ggg = ['(', ')', '+', '-', '*', '/', '^']

    for i in range(len(mass)):
        for key in d_ans:
            for j in range(len(d_check[d_ans[key][-1]])):
                #print(key + '.' + d_check[d_ans[key][-1]][j])
                s1 = key + '.' + d_check[d_ans[key][-1]][j]
                s2 = str(d_ans[key][j])
                k = -1
                while k + len(s1) < len(ans[i]):
                    k += 1
                    if ans[i][k:k + len(s1)] == s1:
                        if (k == 0 or ans[i][k - 1] in ggg) and (k + len(s1) == len(ans[i]) or ans[i][k + len(s1)] in ggg):
                            ans[i] = ans[i][:k] + s2 + ans[i][k + len(s1):]
                            k = -1
                #ans[i] = ans[i].replace(key + '.' + d_check[d_ans[key][-1]][j], str(d_ans[key][j]))
            #print(ans, 'kkk')
            s = '('
            for j in range(len(d_check[d_ans[key][-1]])):
                s += d_ans[key][j]
                s += ','
            #print(s, 'ggg')
            s = s[:len(s) - 1]
            s += ')'
            if ans[i] == key:
                ans[i] = s

    print(ans, 'jjj')
    ans2 = []
    for i in range(len(ans)):
        ans2.append(ans[i].split(','))
        #print(ans2[i], 'fff')
        if len(ans2[i]) > 1:
            ans2[i][0] = ans2[i][0][1:]
            ans2[i][-1] = ans2[i][-1][:len(ans2[i][-1]) - 1]

    return ans2

def c_another_input(mass):
    for i in range(len(mass)):
        mass[i] = mass[i].replace(' ', '')
        mass[i] = mass[i].replace('f(', 'f[')

    for i in range(len(mass)):
        ggg = ['(', ')', '+', '-', '*', '/', '^']

        for i1 in c_ans:
            for j in c_check[c_ans[i1][-1]]:
                s1 = i1 + '.' + j
                s2 = '(' + c_ans[i1][c_check[c_ans[i1][-1]].index(j)] + ')'
                k = -1
                while k + len(s1) < len(mass[i]):
                    k += 1
                    if mass[i][k:k + len(s1)] == s1:
                        if (k == 0 or mass[i][k - 1] in ggg) and (k + len(s1) == len(mass[i]) or mass[i][k + len(s1)] in ggg):
                            mass[i] = mass[i][:k] + s2 + mass[i][k + len(s1):]
                            k = -1

        for i1 in c_ans:
            s1 = i1
            s2 = '['
            for j in range(len(c_ans[i1]) - 1):
                s2 += c_ans[i1][j]
                s2 += ','
            s2 = s2[:len(s2) - 1]
            s2 += ']'
            k = -1
            while k + len(s1) < len(mass[i]):
                k += 1
                if mass[i][k:k + len(s1)] == s1:
                    if (k == 0 or mass[i][k - 1] in ggg) and (k + len(s1) == len(mass[i]) or mass[i][k + len(s1)] in ggg):
                        mass[i] = mass[i][:k] + s2 + mass[i][k + len(s1):]
                        k = -1

        mass[i] = mass[i].split(',')
        if len(mass[i]) >= 2:
            mass[i][0] = mass[i][0][1:]
            mass[i][-1] = mass[i][-1][:len(mass[i][-1]) - 1]

    for i in range(len(mass)):
        for j in range(len(mass[i])):
            mass[i][j] = mass[i][j].replace('[', '(')
            mass[i][j] = mass[i][j].replace(']', ')')

    print(mass, 'gggg')

    return mass

def two_names(s):
    if s.count(',') != 1:
        return ['', '']
    if s[0] == ',':
        return ['', '']
    if s[-1] == ',':
        return ['', '']
    s1 = ''
    for i in range(len(s)):
        if s[i] != ' ':
            s1 += s[i]
    s = s1
    s1 = s[:s.index(',')]
    s2 = s[s.index(',') + 1:]
    for i in range(len(s1)):
        if not s1[i] in d_name:
            return ['', '']
    for i in range(len(s2)):
        if not s2[i] in d_name:
            return ['', '']
    return [s1, s2]

def new_val(aa, x, y, i):
    d1_self.ids['t1' + str(i)].text = aa
    d1_self.ids['t2' + str(i)].text = x
    d1_self.ids['t3' + str(i)].text = y

def c_new_val(aa, x, i):
    c1_self.ids['t1' + str(i)].text = aa
    c1_self.ids['t2' + str(i)].text = x

def new_rand(aa, x, y):
    #print(aa, x, y)
    if x[0].count(' ') == len(x[0]):
        return
    if y[0].count(' ') == len(y[0]):
        return
    x = wolfram(x[0])
    y = wolfram(y[0])
    print(aa, x, y)
    for i in range(len(aa)):
        if not aa[i] in d_name:
            return
    if len(aa) == 0:
        return
    if aa in d_ans:
        print('error')
    else:
        d_ans[aa] = [x, y, 0]
        d_label.append([aa, x, y])
        f = open('clear.txt', 'w+')
        f.write(str(len(d_ans)) + '\n')
        for i in d_ans:
            f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
        f.close()
        if len(d_label) - a * (col - 1) < col:
            if len(x) >= 20:
                x = '...'
            if len(y) >= 20:
                y = '...'
            new_val(aa, x, y, len(d_label) - a * (col - 1))
        else:
            pass
        print(d_ans)

def middle(aa, b, c):
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    if b[1].count(' ') == len(b[1]):
        return
    if c[1].count(' ') == len(c[1]):
        return
    print(aa, b, c)
    for i in range(len(aa)):
        if not aa[i] in d_name:
            return
    if len(aa) == 0:
        return
    if aa == 'error' and b == 'error' and c == 'error':
        print('error')
        return
    if aa in d_ans:
        print('error')
    else:
        new_x = wolfram('((' + b[0] + ')' + '+(' + c[0] + '))/2')
        new_y = wolfram('((' + b[1] + ')' + '+(' + c[1] + '))/2')
        d_ans[aa] = [new_x, new_y, 0]
        d_label.append([aa, new_x, new_y])
        f = open('clear.txt', 'w+')
        f.write(str(len(d_ans)) + '\n')
        for i in d_ans:
            f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
        f.close()
        if len(d_label) - a * (col - 1) < col:
            if len(new_x) >= 20:
                new_x = '...'
            if len(new_y) >= 20:
                new_y = '...'
            new_val(aa, new_x, new_y, len(d_label) - a * (col - 1))
        else:
            pass
        print(d_ans)

def new_line(aa, mas1, mas2):
    if mas1[0].count(' ') == len(mas1[0]):
        return
    if mas2[0].count(' ') == len(mas2[0]):
        return
    if mas1[1].count(' ') == len(mas1[1]):
        return
    if mas2[1].count(' ') == len(mas2[1]):
        return
    for i in range(len(aa)):
        if not aa[i] in d_name:
            return
    if len(aa) == 0:
        return
    mas1[0] = '(' + wolfram(mas1[0]) + ')'
    mas2[0] = '(' + wolfram(mas2[0]) + ')'
    mas1[1] = '(' + wolfram(mas1[1]) + ')'
    mas2[1] = '(' + wolfram(mas2[1]) + ')'
    print(aa, mas1, mas2)
    if aa == 'error':
        print('error')
        return
    if aa in d_ans:
        print('error')
    else:
        if mas1[0] == mas2[0]:
            new_k = 'vertical'
            new_b = mas1[0]
        else:
            new_k = wolfram('(' + mas2[1] + '-' + mas1[1] + ')/(' + mas2[0] + '-' + mas1[0] + ')')
            new_b = wolfram(mas1[1] + '-' + new_k + '*' + mas1[0])
        #print('(' + mas2[1] + '-' + mas1[1] + ')/(' + mas2[0] + '-' + mas1[0] + ')')
        #print(mas1[1] + '-' + new_k + '*' + mas1[0])
        #print(new_k, new_b)
        ll = wolfram('((' + mas1[0] + '-' + mas2[0] + ')**2+(' + mas1[1] + '-' + mas2[1] + ')**2)^0.5')
        new_k = wolfram(new_k)
        new_b = wolfram(new_b)
        d_ans[aa] = [new_k, new_b, wolfram(mas1[0]), wolfram(mas1[1]), wolfram(mas2[0]), wolfram(mas2[1]), wolfram(ll), 1]
        d_label.append([aa, new_k, new_b])
        if len(d_label) - a * (col - 1) < col:
            if len(new_k) >= 20:
                new_k = '...'
            if len(new_b) >= 20:
                new_b = '...'
            new_val(aa, new_k, new_b, len(d_label) - a * (col - 1))
        else:
            pass
        print(d_ans)
    f = open('clear.txt', 'w+')
    f.write(str(len(d_ans)) + '\n')
    for i in d_ans:
        f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
    f.close()

def peres_line(aa, mas1, mas2):
    if mas1[0].count(' ') == len(mas1[0]):
        return
    if mas2[0].count(' ') == len(mas2[0]):
        return
    if mas1[1].count(' ') == len(mas1[1]):
        return
    if mas2[1].count(' ') == len(mas2[1]):
        return

    for i in range(len(aa)):
        if not aa[i] in d_name:
            return
    if len(aa) == 0:
        return
    print(aa, mas1, mas2, ' ggg')
    k1 = '(' + wolfram(mas1[0]) + ')'
    k2 = '(' + wolfram(mas2[0]) + ')'
    b1 = '(' + wolfram(mas1[1]) + ')'
    b2 = '(' + wolfram(mas2[1]) + ')'
    if aa in d_ans:
        print('error')
        return
    if k1 == k2:
        print('error')
        return

    if k1 != '(vertical)' and k2 != '(vertical)':
        new_x = wolfram('(' + b2 + '-' + b1 + ')/(' + k1 + '-' + k2 + ')')
        new_y = wolfram('(' + new_x + ')' + '*' + k1 + '+' + b1)
    else:
        if k1 == '(vertical)':
            new_x = wolfram(b1)
            new_y = wolfram(b1 + '*' + k2 + '+' + b2)
        else:
            new_x = wolfram(b2)
            new_y = wolfram(b2 + '*' + k1 + '+' + b1)

    d_ans[aa] = [new_x, new_y, 0]
    d_label.append([aa, new_x, new_y])
    if len(d_label) - a * (col - 1) < col:
        if len(new_x) >= 20:
            new_x = '...'
        if len(new_y) >= 20:
            new_y = '...'
        new_val(aa, new_x, new_y, len(d_label) - a * (col - 1))
    else:
        pass
    print(d_ans)
    f = open('clear.txt', 'w+')
    f.write(str(len(d_ans)) + '\n')
    for i in d_ans:
        f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
    f.close()

def new_circle(aa, mas1, r1):
    if mas1[0].count(' ') == len(mas1[0]):
        return
    if mas1[1].count(' ') == len(mas1[1]):
        return
    if r1[0].count(' ') == len(r1[0]):
        return
    for i in range(len(aa)):
        if not aa[i] in d_name:
            return
    if len(aa) == 0:
        return
    r1 = wolfram(r1[0])
    mas1[0] = wolfram(mas1[0])
    mas1[1] = wolfram(mas1[1])
    print(aa, mas1, r1)

    if aa in d_ans:
        print('error')
    else:
        d_ans[aa] = [mas1[0], mas1[1], r1, 2]
        s = '(' + mas1[0] + ',' + mas1[1] + ')'
        d_label.append([aa, s, r1])
        if len(d_label) - a * (col - 1) < col:
            if len(s) >= 20:
                s = '...'
            if len(r1) >= 20:
                r1 = '...'
            new_val(aa, s, r1, len(d_label) - a * (col - 1))
        else:
            pass
        print(d_ans)
    f = open('clear.txt', 'w+')
    f.write(str(len(d_ans)) + '\n')
    for i in d_ans:
        f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
    f.close()

def peres_circle_line(aa, mas1, mas2):
    if mas1[0].count(' ') == len(mas1[0]):
        return
    if mas2[0].count(' ') == len(mas2[0]):
        return
    if mas1[1].count(' ') == len(mas1[1]):
        return
    if mas2[1].count(' ') == len(mas2[1]):
        return
    if mas1[2].count(' ') == len(mas1[2]):
        return
    for i in range(len(aa[0])):
        if not aa[0][i] in d_name:
            return
    if len(aa[0]) == 0:
        return
    if aa[0] in d_ans:
        return
    for i in range(len(aa[1])):
        if not aa[1][i] in d_name:
            return
    if len(aa[1]) == 0:
        return
    if aa[1] in d_ans:
        return
    mas1[0] = wolfram(mas1[0])
    mas1[1] = wolfram(mas1[1])
    mas1[2] = wolfram(mas1[2])
    mas2[0] = wolfram(mas2[0])
    mas2[1] = wolfram(mas2[1])
    print(aa, mas1, mas2, 'peres')

    x = '(' + mas1[0] + ')'
    y = '(' + mas1[1] + ')'
    r = '(' + mas1[2] + ')'
    k = '(' + mas2[0] + ')'
    b = '(' + mas2[1] + ')'
    if k != '(vertical)':
        a1 = '(' + '1' + '+' + k + '*' + k + ')'
        b1 = '(' + '2*' + b + '*' + k + '-2*' + k + '*' + y + '-2*' + x + ')'
        c11 = '(' + b + '*' + b + '-2*' + b + '*' + y + '+' + x + '*' + x + '+' + y + '*' + y + '-' + r + '*' + r + ')'
        D = '(' + b1 + '*' + b1 + '-' + '4*' + a1 + '*' + c11 + ')'
        #print(a1, b1, c11, D)
        x11 = '(-' + b1 + '+(' + D + '^0.5))/(2*' + a1 + ')'
        x12 = '(-' + b1 + '-(' + D + '^0.5))/(2*' + a1 + ')'
        x11 = '(' + wolfram(x11) + ')'
        x12 = '(' + wolfram(x12) + ')'
        #print(x11, x12, type(x11), type(x12))
        if x11 == x12:
            y1 = wolfram(k + '*' + x11 + '+' + b)
            x11 = wolfram(x11)

            d_ans[aa[0]] = [x11, y1, 0]
            d_label.append([aa[0], x11, y1])
            if len(d_label) - a * (col - 1) < col:
                if len(x11) >= 20:
                    x11 = '...'
                if len(y1) >= 20:
                    y1 = '...'
                new_val(aa[0], x11, y1, len(d_label) - a * (col - 1))
            else:
                pass
        else:
            y11 = wolfram(k + '*' + x11 + '+' + b)
            x11 = wolfram(x11)

            d_ans[aa[0]] = [x11, y11, 0]
            d_label.append([aa[0], x11, y11])
            if len(d_label) - a * (col - 1) < col:
                if len(x11) >= 20:
                    x11 = '...'
                if len(y11) >= 20:
                    y11 = '...'
                new_val(aa[0], x11, y11, len(d_label) - a * (col - 1))
            else:
                pass

            y12 = wolfram(k + '*' + x12 + '+' + b)
            x12 = wolfram(x12)

            d_ans[aa[1]] = [x12, y12, 0]
            d_label.append([aa[1], x12, y12])
            if len(d_label) - a * (col - 1) < col:
                if len(x12) >= 20:
                    x12 = '...'
                if len(y12) >= 20:
                    y12 = '...'
                new_val(aa[1], x12, y12, len(d_label) - a * (col - 1))
            else:
                pass
    else:
        a1 = '1'
        b1 = '-2*' + y
        c11 = '(' + y + '*' + y + '+(' + x + '-' + b + ')^2-' + r + '*' + r + ')'
        D = '(' + b1 + '*' + b1 + '-' + '4*' + a1 + '*' + c11 + ')'
        y11 = '(-' + b1 + '+' + D + '^0.5)/(2*' + a1 + ')'
        y12 = '(-' + b1 + '-' + D + '^0.5)/(2*' + a1 + ')'
        y11 = wolfram(y11)
        y12 = wolfram(y12)
        if y11 == y12:
            d_ans[aa[0]] = [b, y11, 0]
            d_label.append([aa[0], b, y11])
            if len(d_label) - a * (col - 1) < col:
                if len(b) >= 20:
                    b = '...'
                if len(y11) >= 20:
                    y11 = '...'
                new_val(aa[0], b, y11, len(d_label) - a * (col - 1))
            else:
                pass
        else:
            d_ans[aa[0]] = [b, y11, 0]
            d_label.append([aa[0], b, y11])
            if len(d_label) - a * (col - 1) < col:
                if len(b) >= 20:
                    b = '...'
                if len(y11) >= 20:
                    y11 = '...'
                new_val(aa[0], b, y11, len(d_label) - a * (col - 1))
            else:
                pass

            d_ans[aa[1]] = [b, y12, 0]
            d_label.append([aa[1], b, y12])
            if len(d_label) - a * (col - 1) < col:
                if len(b) >= 20:
                    b = '...'
                if len(y12) >= 20:
                    y12 = '...'
                new_val(aa[1], b, y12, len(d_label) - a * (col - 1))
            else:
                pass
    f = open('clear.txt', 'w+')
    f.write(str(len(d_ans)) + '\n')
    for i in d_ans:
        f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
    f.close()

def peres_circles(aa, mas1, mas2):
    if mas1[0].count(' ') == len(mas1[0]):
        return
    if mas2[0].count(' ') == len(mas2[0]):
        return
    if mas1[1].count(' ') == len(mas1[1]):
        return
    if mas2[1].count(' ') == len(mas2[1]):
        return
    if mas1[2].count(' ') == len(mas1[2]):
        return
    if mas2[2].count(' ') == len(mas2[2]):
        return
    for i in range(len(aa[0])):
        if not aa[0][i] in d_name:
            return
    if len(aa[0]) == 0:
        return
    if aa[0] in d_ans:
        return
    for i in range(len(aa[1])):
        if not aa[1][i] in d_name:
            return
    if len(aa[1]) == 0:
        return
    if aa[1] in d_ans:
        return
    mas1[0] = wolfram(mas1[0])
    mas1[1] = wolfram(mas1[1])
    mas1[2] = wolfram(mas1[2])
    mas2[0] = wolfram(mas2[0])
    mas2[1] = wolfram(mas2[1])
    mas2[2] = wolfram(mas2[2])
    print(aa, mas1, mas2)

    x1 = '(' + mas1[0] + ')'
    y1 = '(' + mas1[1] + ')'
    r1 = '(' + mas1[2] + ')'
    x2 = '(' + mas2[0] + ')'
    y2 = '(' + mas2[1] + ')'
    r2 = '(' + mas2[2] + ')'

    a1 = '(-2*' + x1 + ')'
    b1 = '(-2*' + y1 + ')'
    c11 = '(' + x1 + '*' + x1 + '+' + y1 + '*' + y1 + '-' + r1 + '*' + r1 + ')'
    a2 = '(-2*' + x2 + ')'
    b2 = '(-2*' + y2 + ')'
    c22 = '(' + x2 + '*' + x2 + '+' + y2 + '*' + y2 + '-' + r2 + '*' + r2 + ')'

    a1 = '(' + wolfram(a1) + ')'
    b1 = '(' + wolfram(b1) + ')'
    c11 = '(' + wolfram(c11) + ')'
    a2 = '(' + wolfram(a2) + ')'
    b2 = '(' + wolfram(b2) + ')'
    c22 = '(' + wolfram(c22) + ')'
    print(a1, b1, c11, a2, b2, c22)

    if y1 == y2:
        x = '(' + c22 + '-' + c11 + ')/(' + a1 + '-' + a2 + ')'
        x = '(' + wolfram(x) + ')'
        a11 = '1'
        b11 = '(-2*' + y1 + ')'
        c111 = '(' + x + '*' + x + '+' + x1 + '*' + x1 + '-2*' + x1 + '*' + x + '+' + y1 + '*' + y1 + '-' + r1 + '*' + r1 + ')'
        a11 = '(' + wolfram(a11) + ')'
        b11 = '(' + wolfram(b11) + ')'
        c111 = '(' + wolfram(c111) + ')'
        D = '(' + b11 + '*' + b11 + '-4*' + a11 + '*' + c111 + ')'
        D = '(' + wolfram(D) + ')'
        #print(a11, b11, c111, D)
        if D == '(0)':
            y = '(-' + b11 + ')/(2*' + a11 + ')'
            y = wolfram(y)
            x = x[1:len(x) - 1]
            d_ans[aa[0]] = [x, y, 0]
            d_label.append([aa[0], x, y])
            if len(d_label) - a * (col - 1) < col:
                if len(x) >= 20:
                    x = '...'
                if len(y) >= 20:
                    y = '...'
                new_val(aa[0], x, y, len(d_label) - a * (col - 1))
            else:
                pass
            print(d_ans)
        else:
            yy1 = '(-' + b11 + '+(' + D + ')' + '^0.5)/(2*' + a11 + ')'
            yy1 = wolfram(yy1)
            d_ans[aa[0]] = [x, yy1, 0]
            d_label.append([aa[0], x, yy1])
            if len(d_label) - a * (col - 1) < col:
                if len(x) >= 20:
                    x = '...'
                if len(yy1) >= 20:
                    yy1 = '...'
                new_val(aa[0], x, yy1, len(d_label) - a * (col - 1))
            else:
                pass

            yy2 = '(-' + b11 + '-(' + D + ')' + '^0.5)/(2*' + a11 + ')'
            yy2 = wolfram(yy2)
            d_ans[aa[1]] = [x, yy2, 0]
            d_label.append([aa[1], x, yy2])
            if len(d_label) - a * (col - 1) < col:
                if len(x) >= 20:
                    x = '...'
                if len(yy2) >= 20:
                    yy2 = '...'
                new_val(aa[1], x, yy2, len(d_label) - a * (col - 1))
            else:
                pass
    else:
        aa1 = '(1+' + a2 + '*' + a2 + '/((' + b1 + '-' + b2 + ')^2)-' + '2*' + a1 + '*' + a2 + '/((' + b1 + '-' + b2 + ')^2)+' + a1 + '*' + a1 + '/((' + b1 + '-' + b2 + ')^2))'
        bb1 = '(2*' + a1 + '*' + c11 + '/((' + b1 + '-' + b2 + ')^2)-' + '2*' + a1 + '*' + c22 + '/((' + b1 + '-' + b2 + ')^2)-' + a1 + '*' + b1 + '/((' + b1 + '-' + b2 + '))-' + '2*' + a2 + '*' + c11 + '/((' + b1 + '-' + b2 + ')^2)+' + '2*' + a2 + '*' + c22 + '/((' + b1 + '-' + b2 + ')^2)+' + a2 + '*' + b1 + '/((' + b1 + '-' + b2 + '))+' + a1 + ')'
        cc1 = '(' + c11 + '*' + c11 + '/((' + b1 + '-' + b2 + ')^2)-' + '2*' + c11 + '*' + c22 + '/((' + b1 + '-' + b2 + ')^2)-' + b1 + '*' + c11 + '/((' + b1 + '-' + b2 + '))+' + c22 + '*' + c22 + '/((' + b1 + '-' + b2 + ')^2)+' + b1 + '*' + c22 + '/((' + b1 + '-' + b2 + '))+' + c11 + ')'
        #print(aa1)
        aa1 = '(' + wolfram(aa1) + ')'
        bb1 = '(' + wolfram(bb1) + ')'
        cc1 = '(' + wolfram(cc1) + ')'
        D = '(' + bb1 + '*' + bb1 + '-4*' + aa1 + '*' + cc1 + ')'
        D = '(' + wolfram(D) + ')'
        #print(aa1, bb1, cc1, D, 'svjfsvfv')
        if D == '(0)':
            x = '(-' + bb1 + ')/(2*' + aa1 + ')'
            x = '(' + wolfram(x) + ')'
            y = '(' + c22 + '-' + c11 + '-(' + a1 + '-' + a2 + ')*' + x + ')/(' + b1 + '-' + b2 + ')'
            y = wolfram(y)
            x = wolfram(x)

            d_ans[aa[0]] = [x, y, 0]
            d_label.append([aa[0], x, y])
            if len(d_label) - a * (col - 1) < col:
                if len(x) >= 20:
                    x = '...'
                if len(y) >= 20:
                    y = '...'
                new_val(aa[0], x, y, len(d_label) - a * (col - 1))
            else:
                pass
            print(d_ans)
        else:
            xx1 = '(-' + bb1 + '+' + D + '^0.5)/(2*' + aa1 + ')'
            xx2 = '(-' + bb1 + '-' + D + '^0.5)/(2*' + aa1 + ')'
            xx1 = '(' + wolfram(xx1) + ')'
            xx2 = '(' + wolfram(xx2) + ')'
            yy1 = '(' + c22 + '-' + c11 + '-(' + a1 + '-' + a2 + ')*' + xx1 + ')/(' + b1 + '-' + b2 + ')'
            yy2 = '(' + c22 + '-' + c11 + '-(' + a1 + '-' + a2 + ')*' + xx2 + ')/(' + b1 + '-' + b2 + ')'
            yy1 = wolfram(yy1)
            yy2 = wolfram(yy2)
            xx1 = wolfram(xx1)
            xx2 = wolfram(xx2)

            d_ans[aa[0]] = [xx1, yy1, 0]
            d_label.append([aa[0], xx1, yy1])
            if len(d_label) - a * (col - 1) < col:
                if len(xx1) >= 20:
                    xx1 = '...'
                if len(yy1) >= 20:
                    yy1 = '...'
                new_val(aa[0], xx1, yy1, len(d_label) - a * (col - 1))
            else:
                pass
            print(d_ans)

            d_ans[aa[1]] = [xx2, yy2, 0]
            d_label.append([aa[1], xx2, yy2])
            if len(d_label) - a * (col - 1) < col:
                if len(xx2) >= 20:
                    xx2 = '...'
                if len(yy2) >= 20:
                    yy2 = '...'
                new_val(aa[1], xx2, yy2, len(d_label) - a * (col - 1))
            else:
                pass
            print(d_ans)
    f = open('clear.txt', 'w+')
    f.write(str(len(d_ans)) + '\n')
    for i in d_ans:
        f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
    f.close()

def bis(aa, mas1, mas2, mas3):
    if mas1[0].count(' ') == len(mas1[0]):
        return
    if mas2[0].count(' ') == len(mas2[0]):
        return
    if mas1[1].count(' ') == len(mas1[1]):
        return
    if mas2[1].count(' ') == len(mas2[1]):
        return
    if mas3[0].count(' ') == len(mas3[0]):
        return
    if mas3[1].count(' ') == len(mas3[1]):
        return
    for i in range(len(aa)):
        if not aa[i] in d_name:
            return
    if len(aa) == 0:
        return
    if aa in d_ans:
        print('error')
        return
    x1 = '(' + wolfram(mas1[0]) + ')'
    y1 = '(' + wolfram(mas1[1]) + ')'
    x2 = '(' + wolfram(mas2[0]) + ')'
    y2 = '(' + wolfram(mas2[1]) + ')'
    x3 = '(' + wolfram(mas3[0]) + ')'
    y3 = '(' + wolfram(mas3[1]) + ')'

    l1 = '((' + '(' + x2 + '-' + x1 + ')**2+(' + y2 + '-' + y1 + ')**2)**0.5)'
    l2 = '((' + '(' + x3 + '-' + x1 + ')**2+(' + y3 + '-' + y1 + ')**2)**0.5)'
    l1 = '(' + wolfram(l1) + ')'
    l2 = '(' + wolfram(l2) + ')'
    k = l1 + '/(' + l1 + '+' + l2 + ')'
    k = '(' + wolfram(k) + ')'
    new_x = x2 + '+(' + x3 + '-' + x2 + ')*' + k
    new_y = y2 + '+(' + y3 + '-' + y2 + ')*' + k
    new_x = wolfram(new_x)
    new_y = wolfram(new_y)
    d_ans[aa] = [new_x, new_y, 0]
    d_label.append([aa, new_x, new_y])
    if len(d_label) - a * (col - 1) < col:
        if len(new_x) >= 20:
            new_x = '...'
        if len(new_y) >= 20:
            new_y = '...'
        new_val(aa, new_x, new_y, len(d_label) - a * (col - 1))
    else:
        pass
    print(d_ans)
    f = open('clear.txt', 'w+')
    f.write(str(len(d_ans)) + '\n')
    for i in d_ans:
        f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
    f.close()

def new_par(aa, mas1, mas2):
    if mas1[0].count(' ') == len(mas1[0]):
        return
    if mas2[0].count(' ') == len(mas2[0]):
        return
    if mas2[1].count(' ') == len(mas2[1]):
        return
    for i in range(len(aa)):
        if not aa[i] in d_name:
            return
    if len(aa) == 0:
        return
    print(aa, mas1, mas2)
    k = '(' + mas1[0] + ')'
    x = '(' + mas2[0] + ')'
    y = '(' + mas2[1] + ')'
    if k != '(vertical)':
        new_b = y + '-' + k + '*' + x
        new_b = wolfram(new_b)
        k = wolfram(k)
        d_ans[aa] = [k, new_b, 0, 0, 0, 0, 0, 1]
        d_label.append([aa, k, new_b])
        if len(d_label) - a * (col - 1) < col:
            if len(k) >= 20:
                k = '...'
            if len(new_b) >= 20:
                new_b = '...'
            new_val(aa, k, new_b, len(d_label) - a * (col - 1))
        else:
            pass
        print(d_ans)
    else:
        k = 'vertical'
        new_b = wolfram(x)
        d_ans[aa] = [k, new_b, 0, 0, 0, 0, 0, 1]
        d_label.append([aa, k, new_b])
        if len(d_label) - a * (col - 1) < col:
            if len(k) >= 20:
                k = '...'
            if len(new_b) >= 20:
                new_b = '...'
            new_val(aa, k, new_b, len(d_label) - a * (col - 1))
        else:
            pass
        print(d_ans)
    f = open('clear.txt', 'w+')
    f.write(str(len(d_ans)) + '\n')
    for i in d_ans:
        f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
    f.close()

def perpend(aa, mas1, mas2):
    if mas1[0].count(' ') == len(mas1[0]):
        return
    if mas2[0].count(' ') == len(mas2[0]):
        return
    if mas2[1].count(' ') == len(mas2[1]):
        return
    for i in range(len(aa)):
        if not aa[i] in d_name:
            return
    if len(aa) == 0:
        return
    print(aa, mas1, mas2)
    k = '(' + mas1[0] + ')'
    x = '(' + mas2[0] + ')'
    y = '(' + mas2[1] + ')'
    if k == '(0)':
        new_k = 'vertical'
        new_b = wolfram(x)
    else:
        new_k = '((-1)/' + k + ')'
        new_b = y + '-' + new_k + '*' + x
        new_k = wolfram(new_k)
        new_b = wolfram(new_b)
    d_ans[aa] = [new_k, new_b, 0, 0, 0, 0, 0, 1]
    d_label.append([aa, new_k, new_b])
    if len(d_label) - a * (col - 1) < col:
        if len(new_k) >= 20:
            new_k = '...'
        if len(new_b) >= 20:
            new_b = '...'
        new_val(aa, new_k, new_b, len(d_label) - a * (col - 1))
    else:
        pass
    print(d_ans)
    f = open('clear.txt', 'w+')
    f.write(str(len(d_ans)) + '\n')
    for i in d_ans:
        f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
    f.close()

def cas(aa, mas1, mas2):
    if mas1[0].count(' ') == len(mas1[0]):
        return
    if mas2[0].count(' ') == len(mas2[0]):
        return
    if mas1[1].count(' ') == len(mas1[1]):
        return
    if mas2[1].count(' ') == len(mas2[1]):
        return
    if mas1[2].count(' ') == len(mas1[2]):
        return
    for i in range(len(aa[0])):
        if not aa[0][i] in d_name:
            return
    if len(aa[0]) == 0:
        return
    if aa[0] in d_ans:
        return
    for i in range(len(aa[1])):
        if not aa[1][i] in d_name:
            return
    if len(aa[1]) == 0:
        return
    if aa[1] in d_ans:
        return
    print(aa, mas1, mas2)
    x = '(' + wolfram(mas1[0]) + ')'
    y = '(' + wolfram(mas1[1]) + ')'
    r = '(' + wolfram(mas1[2]) + ')'
    x1 = '(' + wolfram(mas2[0]) + ')'
    y1 = '(' + wolfram(mas2[1]) + ')'

    a1 = '(' + wolfram('(-2*' + x + ')') + ')'
    b1 = '(' + wolfram('(-2*' + y + ')') + ')'
    cc1 = '(' + wolfram(y + '*' + y + '+' + x + '*' + x + '-' + r + '*' + r) + ')'

    a2 = '(' + wolfram('(-' + x1 + '-' + x + ')') + ')'
    b2 = '(' + wolfram('(-' + y1 + '-' + y + ')') + ')'
    cc2 = '(' + wolfram('(' + y + '*' + y1 + '+' + x + '*' + x1 + ')') + ')'

    x_a = '((' + b1 + '-' + b2 + ')**2+(' + a1 + '-' + a2 + ')**2)'
    x_b = '(2*(' + a1 + '-' + a2 + ')*(' + cc1 + '-' + cc2 + ')+(' + a1 + '*' + '((' + b1 + '-' + b2 + ')**2))+'
    x_b += '(' + b1 + '*' + '(' + b2 + '-' + b1 + ')*(' + a1 + '-' + a2 + ')))'
    x_c = '(' + '((' + cc1 + '-' + cc2 + ')**2)+'
    x_c += '(' + b1 + '*' + '(' + b1 + '-' + b2 + ')*' + '(' + cc2 + '-' + cc1 + '))+'
    x_c += '(' + cc1 + '*' + '((' + b1 + '-' + b2 + ')**2)))'

    x_a = wolfram(x_a)
    x_b = wolfram(x_b)
    x_c = wolfram(x_c)

    #print(x_a, x_b, x_c, 'rrr')

    x_a = '(' + x_a + ')'
    x_b = '(' + x_b + ')'
    x_c = '(' + x_c + ')'

    D = x_b + '*' + x_b + '-4*' + x_a + '*' + x_c

    if y == y1:
        new_x = '(-' + x_b + ')/(2*' + x_a + ')'
        new_x = '(' + wolfram(new_x) + ')'

        y_a = '1'
        y_b = b1
        y_c = '(' + new_x + '*' + new_x + '+' + '(' + a1 + '*' + new_x + ')' + '+' + cc1 + ')'
        #print(y_a, y_b, y_c)

        y_c = '(' + wolfram(y_c) + ')'
        #print(y_a, y_b, y_c)

        D = y_b + '*' + y_b + '-4*' + y_a + '*' + y_c

        new_y1 = '(-' + y_b + '+(' + D + ')**0.5)/(2*' + y_a + ')'
        new_y2 = '(-' + y_b + '-(' + D + ')**0.5)/(2*' + y_a + ')'

        new_y1 = wolfram(new_y1)
        new_y2 = wolfram(new_y2)

        new_x = new_x[1:len(new_x) - 1]

        d_ans[aa[0]] = [new_x, new_y1, 0]
        d_label.append([aa[0], new_x, new_y1])
        if len(d_label) - a * (col - 1) < col:
            if len(new_x) >= 20:
                new_x = '...'
            if len(new_y1) >= 20:
                new_y1 = '...'
            new_val(aa[0], new_x, new_y1, len(d_label) - a * (col - 1))
        else:
            pass

        d_ans[aa[1]] = [new_x, new_y2, 0]
        d_label.append([aa[1], new_x, new_y2])
        if len(d_label) - a * (col - 1) < col:
            if len(new_x) >= 20:
                new_x = '...'
            if len(new_y2) >= 20:
                new_y2 = '...'
            new_val(aa[1], new_x, new_y2, len(d_label) - a * (col - 1))
        else:
            pass

        #print(new_x)

    else:
        new_x1 = '(-' + x_b + '+(' + D + ')**0.5)/(2*' + x_a + ')'
        new_x2 = '(-' + x_b + '-(' + D + ')**0.5)/(2*' + x_a + ')'

        new_x1 = '(' + wolfram(new_x1) + ')'
        new_x2 = '(' + wolfram(new_x2) + ')'

        new_y1 = '(' + '(' + a2 + '-' + a1 + ')*' + new_x1 + '+' + cc2 + '-' + cc1 + ')/'
        new_y1 += '(' + b1 + '-' + b2 + ')'

        new_y2 = '(' + '(' + a2 + '-' + a1 + ')*' + new_x2 + '+' + cc2 + '-' + cc1 + ')/'
        new_y2 += '(' + b1 + '-' + b2 + ')'

        new_x1 = new_x1[1:len(new_x1) - 1]
        new_x2 = new_x2[1:len(new_x2) - 1]
        new_y1 = wolfram(new_y1)
        new_y2 = wolfram(new_y2)

        d_ans[aa[0]] = [new_x1, new_y1, 0]
        d_label.append([aa[0], new_x1, new_y1])
        if len(d_label) - a * (col - 1) < col:
            if len(new_x1) >= 20:
                new_x1 = '...'
            if len(new_y1) >= 20:
                new_y1 = '...'
            new_val(aa[0], new_x1, new_y1, len(d_label) - a * (col - 1))
        else:
            pass

        d_ans[aa[1]] = [new_x2, new_y2, 0]
        d_label.append([aa[1], new_x2, new_y2])
        if len(d_label) - a * (col - 1) < col:
            if len(new_x2) >= 20:
                new_x2 = '...'
            if len(new_y2) >= 20:
                new_y2 = '...'
            new_val(aa[1], new_x2, new_y2, len(d_label) - a * (col - 1))
        else:
            pass

        #print(new_x1, new_x2)

    f = open('clear.txt', 'w+')
    f.write(str(len(d_ans)) + '\n')
    for i in d_ans:
        f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
    f.close()



def C_new_rand(aa, x):
    for i in range(len(aa)):
        if not aa[i] in c_name:
            return
    if len(aa) == 0:
        return
    if x[0].count(' ') == len(x[0]):
        return
    x = c_wolfram(x[0])

    if aa in c_ans:
        print('error')
    else:
        c_ans[aa] = [x, 0]
        c_label.append([aa, x])

        f = open('c_clear.txt', 'w+')
        f.write(str(len(c_ans)) + '\n')
        for i in c_ans:
            f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
        f.close()

        if len(c_label) - c_a * (col - 1) < col:
            if len(x) >= 20:
                x = '...'
            c_new_val(aa, x, len(c_label) - c_a * (col - 1))
        else:
            pass
        print(c_ans)

def sopr(aa, x):
    for i in range(len(aa)):
        if not aa[i] in c_name:
            return
    if len(aa) == 0:
        return
    if x[0].count(' ') == len(x[0]):
        return
    c_sopr[aa] = c_wolfram(x[0])
    f = open('c_sopr.txt', 'w+')
    f.write(str(len(c_sopr)) + '\n')
    for i in c_sopr:
        f.write(i + ' ' + c_sopr[i] + '\n')
    f.close()

    global_update()

def c_middle(aa, b, c):
    for i in range(len(aa)):
        if not aa[i] in c_name:
            return
    if len(aa) == 0:
        return
    if aa in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    #print(aa, b, c)
    b = '(' + b[0] + ')'
    c = '(' + c[0] + ')'
    x = c_wolfram('(' + b + '+' + c + ')/2')
    if aa in c_ans:
        print('error')
    else:
        c_ans[aa] = [x, 0]
        c_label.append([aa, x])

        f = open('c_clear.txt', 'w+')
        f.write(str(len(c_ans)) + '\n')
        for i in c_ans:
            f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
        f.close()

        if len(c_label) - c_a * (col - 1) < col:
            if len(x) >= 20:
                x = '...'
            c_new_val(aa, x, len(c_label) - c_a * (col - 1))
        else:
            pass
        print(c_ans)

def c_new_line(aa, b, c):
    for i in range(len(aa)):
        if not aa[i] in c_name:
            return
    if len(aa) == 0:
        return
    if aa in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    print(aa, b, c)

    b = '(' + c_wolfram(b[0]) + ')'
    c = '(' + c_wolfram(c[0]) + ')'

    k1 = c_wolfram('f(' + b + ')-f(' + c + ')')
    k2 = c_wolfram(c + '-' + b)
    k3 = c_wolfram('f(' + b + ')*(' + b + '-' + c + ')-' + b + '*(f(' + b + ')-f(' + c + '))')

    l1 = c_wolfram('((' + c + '-' + b + ')*(f(' + c + ')-f(' + b + ')))**0.5')

    c_ans[aa] = [k1, k2, k3, b[1:len(b) - 1], c[1:len(c)-1], l1, 1]
    c_label.append([aa, '(' + k1 + ',' + k2 + ',' + k3 + ')'])

    f = open('c_clear.txt', 'w+')
    f.write(str(len(c_ans)) + '\n')
    for i in c_ans:
        f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
    f.close()

    x = '(' + k1 + ',' + k2 + ',' + k3 + ')'

    if len(c_label) - c_a * (col - 1) < col:
        if len(x) >= 20:
            x = '...'
        c_new_val(aa, x, len(c_label) - c_a * (col - 1))
    else:
        pass
    print(c_ans)

def c_peres_lines(aa, b, c):
    for i in range(len(aa)):
        if not aa[i] in c_name:
            return
    if len(aa) == 0:
        return
    if aa in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    if b[1].count(' ') == len(b[1]):
        return
    if c[1].count(' ') == len(c[1]):
        return
    if b[2].count(' ') == len(b[2]):
        return
    if c[2].count(' ') == len(c[2]):
        return
    print(aa, b, c)

    a1 = '(' + c_wolfram(b[0]) + ')'
    a2 = '(' + c_wolfram(b[1]) + ')'
    a3 = '(' + c_wolfram(b[2]) + ')'
    b1 = '(' + c_wolfram(c[0]) + ')'
    b2 = '(' + c_wolfram(c[1]) + ')'
    b3 = '(' + c_wolfram(c[2]) + ')'

    k1 = '(' + c_wolfram(b3 + '*' + a2 + '-' + a3 + '*' + b2) + ')'
    k2 = '(' + c_wolfram(a1 + '*' + b2 + '-' + b1 + '*' + a2) + ')'

    if k2 != '(0)':
        x = c_wolfram(k1 + '/' + k2)
        c_ans[aa] = [x, 0]
        c_label.append([aa, x])

        f = open('c_clear.txt', 'w+')
        f.write(str(len(c_ans)) + '\n')
        for i in c_ans:
            f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
        f.close()

        if len(c_label) - c_a * (col - 1) < col:
            if len(x) >= 20:
                x = '...'
            c_new_val(aa, x, len(c_label) - c_a * (col - 1))
        else:
            pass
        print(c_ans)
    else:
        print('параллельные')

def c_new_circle(aa, b, c):
    for i in range(len(aa)):
        if not aa[i] in c_name:
            return
    if len(aa) == 0:
        return
    if aa in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    print(aa, b, c)
    x = c_wolfram(b[0])
    c = c_wolfram(c[0])

    c_ans[aa] = [x, c, 2]
    s = '(' + x + ',' + c + ')'
    c_label.append([aa, s])

    f = open('c_clear.txt', 'w+')
    f.write(str(len(c_ans)) + '\n')
    for i in c_ans:
        f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
    f.close()

    if len(c_label) - c_a * (col - 1) < col:
        if len(s) >= 20:
            s = '...'
        c_new_val(aa, s, len(c_label) - c_a * (col - 1))
    else:
        pass
    print(c_ans)

def c_peres_circle_line(aa, b, c):
    for i in range(len(aa[0])):
        if not aa[0][i] in c_name:
            return
    if len(aa[0]) == 0:
        return
    if aa[0] in c_ans:
        return
    for i in range(len(aa[1])):
        if not aa[1][i] in c_name:
            return
    if len(aa[1]) == 0:
        return
    if aa[1] in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    if b[1].count(' ') == len(b[1]):
        return
    if c[1].count(' ') == len(c[1]):
        return
    if c[2].count(' ') == len(c[2]):
        return
    print(aa, b, c)

    x = '(' + c_wolfram(b[0]) + ')'
    r = '(' + c_wolfram(b[1]) + ')'
    a1 = '(' + c_wolfram(c[0]) + ')'
    a2 = '(' + c_wolfram(c[1]) + ')'
    a3 = '(' + c_wolfram(c[2]) + ')'

    b1 = '(' + c_wolfram('(f(' + x + ')*' + a2 + ')-' + a1 + '*' + x + '+' + a3) + ')'
    cc1 = '(' + c_wolfram(r + '*' + r + '*' + a2 + '-' + x + '*f(' + x + ')*' + a2 + '-' + a3 + '*' + x) + ')'

    #print(a1, b1, cc1)

    D = '(' + c_wolfram(b1 + '*' + b1 + '-4*' + a1 + '*' + cc1) + ')'
    x = c_wolfram('(-' + b1 + '+(' + D + '**0.5))/(2*' + a1 + ')')
    c_ans[aa[0]] = [x, 0]
    c_label.append([aa[0], x])

    f = open('c_clear.txt', 'w+')
    f.write(str(len(c_ans)) + '\n')
    for i in c_ans:
        f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
    f.close()

    if len(c_label) - c_a * (col - 1) < col:
        if len(x) >= 20:
            x = '...'
        c_new_val(aa[0], x, len(c_label) - c_a * (col - 1))
    else:
        pass
    #print(c_ans)

    if D != '(0)':
        x = c_wolfram('(-' + b1 + '-(' + D + '**0.5))/(2*' + a1 + ')')
        c_ans[aa[1]] = [x, 0]
        c_label.append([aa[1], x])

        f = open('c_clear.txt', 'w+')
        f.write(str(len(c_ans)) + '\n')
        for i in c_ans:
            f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
        f.close()

        if len(c_label) - c_a * (col - 1) < col:
            if len(x) >= 20:
                x = '...'
            c_new_val(aa[1], x, len(c_label) - c_a * (col - 1))
        else:
            pass
    print(c_ans)

def c_peres_circles(aa, b, c):
    for i in range(len(aa[0])):
        if not aa[0][i] in c_name:
            return
    if len(aa[0]) == 0:
        return
    if aa[0] in c_ans:
        return
    for i in range(len(aa[1])):
        if not aa[1][i] in c_name:
            return
    if len(aa[1]) == 0:
        return
    if aa[1] in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    if b[1].count(' ') == len(b[1]):
        return
    if c[1].count(' ') == len(c[1]):
        return
    print(aa, b, c)

    x = '(' + c_wolfram(b[0]) + ')'
    r1 = '(' + c_wolfram(b[1]) + ')'
    y = '(' + c_wolfram(c[0]) + ')'
    r2 = '(' + c_wolfram(c[1]) + ')'

    k1 = '(' + c_wolfram(r2 + '*' + r2 + '-' + r1 + '*' + r1 + '+' + x + '*f(' + x + ')-' + y + '*f(' + y + ')') + ')'
    k2 = '(' + c_wolfram('f(' + x + ')-f(' + y + ')') + ')'

    a1 = k2
    b1 = '(' + c_wolfram('-' + k1 + '+' + x + '*f(' + x + ')-f(' + x + ')*' + y + '+' + x + '*' + k2) + ')'
    cc1 = '(' + c_wolfram('-' + x + '*' + k1 + '-' + x + '*f(' + x + ')*(' + x + '-' + y + ')+' + r1 + '*' + r1 + '*(' + x + '-' + y + ')') + ')'

    D = '(' + c_wolfram(b1 + '*' + b1 + '-4*' + a1 + '*' + cc1) + ')'
    x = c_wolfram('(-' + b1 + '+(' + D + '**0.5))/(2*' + a1 + ')')
    c_ans[aa[0]] = [x, 0]
    c_label.append([aa[0], x])

    f = open('c_clear.txt', 'w+')
    f.write(str(len(c_ans)) + '\n')
    for i in c_ans:
        f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
    f.close()

    if len(c_label) - c_a * (col - 1) < col:
        if len(x) >= 20:
            x = '...'
        c_new_val(aa[0], x, len(c_label) - c_a * (col - 1))
    else:
        pass
    # print(c_ans)

    if D != '(0)':
        x = c_wolfram('(-' + b1 + '-(' + D + '**0.5))/(2*' + a1 + ')')
        c_ans[aa[1]] = [x, 0]
        c_label.append([aa[1], x])

        f = open('c_clear.txt', 'w+')
        f.write(str(len(c_ans)) + '\n')
        for i in c_ans:
            f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
        f.close()

        if len(c_label) - c_a * (col - 1) < col:
            if len(x) >= 20:
                x = '...'
            c_new_val(aa[1], x, len(c_label) - c_a * (col - 1))
        else:
            pass
    print(c_ans)

def c_bis(aa, b, c, d):
    for i in range(len(aa)):
        if not aa[i] in c_name:
            return
    if len(aa) == 0:
        return
    if aa in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    if d[0].count(' ') == len(d[0]):
        return
    print(aa, b, c, d)

    b = '(' + c_wolfram(b[0]) + ')'
    c = '(' + c_wolfram(c[0]) + ')'
    d = '(' + c_wolfram(d[0]) + ')'

    l1 = '(' + c_wolfram('((' + b + '-' + c + ')*f(' + b + '-' + c + '))**0.5') + ')'
    l2 = '(' + c_wolfram('((' + b + '-' + d + ')*f(' + b + '-' + d + '))**0.5') + ')'
    k = '(' + c_wolfram(l1 + '/(' + l1 + '+' + l2 + ')') + ')'
    #print(l1, l2, k)

    x = c_wolfram(c + '+(' + d + '-' + c + ')*' + k)

    c_ans[aa] = [x, 0]
    c_label.append([aa, x])

    f = open('c_clear.txt', 'w+')
    f.write(str(len(c_ans)) + '\n')
    for i in c_ans:
        f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
    f.close()

    if len(c_label) - c_a * (col - 1) < col:
        if len(x) >= 20:
            x = '...'
        c_new_val(aa, x, len(c_label) - c_a * (col - 1))
    else:
        pass
    print(c_ans)

def c_paral(aa, b, c):
    for i in range(len(aa)):
        if not aa[i] in c_name:
            return
    if len(aa) == 0:
        return
    if aa in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    if b[1].count(' ') == len(b[1]):
        return
    if b[2].count(' ') == len(b[2]):
        return
    print(aa, b, c)

    k1 = '(' + c_wolfram(b[0]) + ')'
    k2 = '(' + c_wolfram(b[1]) + ')'
    c = '(' + c_wolfram(c[0]) + ')'

    k4 = c_wolfram('-' + k1 + '*' + c + '-' + k2 + '*f(' + c + ')')
    k1 = k1[1:len(k1) - 1]
    k2 = k2[1:len(k2) - 1]

    c_ans[aa] = [k1, k2, k4, '0', '0', '0', 1]
    c_label.append([aa, '(' + k1 + ',' + k2 + ',' + k4 + ')'])

    f = open('c_clear.txt', 'w+')
    f.write(str(len(c_ans)) + '\n')
    for i in c_ans:
        f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
    f.close()

    x = '(' + k1 + ',' + k2 + ',' + k4 + ')'

    if len(c_label) - c_a * (col - 1) < col:
        if len(x) >= 20:
            x = '...'
        c_new_val(aa, x, len(c_label) - c_a * (col - 1))
    else:
        pass
    print(c_ans)

def c_perpend(aa, b, c):
    for i in range(len(aa)):
        if not aa[i] in c_name:
            return
    if len(aa) == 0:
        return
    if aa in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    if b[1].count(' ') == len(b[1]):
        return
    if b[2].count(' ') == len(b[2]):
        return
    print(aa, b, c)

    k1 = '(' + c_wolfram(b[0]) + ')'
    k2 = '(' + c_wolfram(b[1]) + ')'

    c = '(' + c_wolfram(c[0]) + ')'

    k1 = '(' + c_wolfram('-' + k1) + ')'

    k3 = c_wolfram('-' + k1 + '*' + c + '-' + k2 + '*f(' + c + ')')
    k1 = k1[1:len(k1) - 1]
    k2 = k2[1:len(k2) - 1]

    c_ans[aa] = [k1, k2, k3, '0', '0', '0', 1]
    c_label.append([aa, '(' + k1 + ',' + k2 + ',' + k3 + ')'])

    f = open('c_clear.txt', 'w+')
    f.write(str(len(c_ans)) + '\n')
    for i in c_ans:
        f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
    f.close()

    x = '(' + k1 + ',' + k2 + ',' + k3 + ')'

    if len(c_label) - c_a * (col - 1) < col:
        if len(x) >= 20:
            x = '...'
        c_new_val(aa, x, len(c_label) - c_a * (col - 1))
    else:
        pass
    print(c_ans)

def c_cas(aa, b, c):
    for i in range(len(aa[0])):
        if not aa[0][i] in c_name:
            return
    if len(aa[0]) == 0:
        return
    if aa[0] in c_ans:
        return
    for i in range(len(aa[1])):
        if not aa[1][i] in c_name:
            return
    if len(aa[1]) == 0:
        return
    if aa[1] in c_ans:
        return
    if b[0].count(' ') == len(b[0]):
        return
    if c[0].count(' ') == len(c[0]):
        return
    if b[1].count(' ') == len(b[1]):
        return
    print(aa, b, c)

    x = '(' + c_wolfram(b[0]) + ')'
    r = '(' + c_wolfram(b[1]) + ')'
    b = '(' + c_wolfram(c[0]) + ')'

    k1 = '(' + c_wolfram('f(' + b + ')-f(' + x + ')') + ')'
    k2 = '(' + c_wolfram(b + '-' + x) + ')'
    k3 = '(' + c_wolfram('2*' + x + '*f(' + x + ')-' + b + '*f(' + x + ')-f(' + b + ')*' + x + '-2*' + r + '*' + r) + ')'

    a1 = '(' + c_wolfram('-' + k1) + ')'
    b1 = '(' + c_wolfram('-' + k3 + '-f(' + x + ')*' + k2 + '+' + k1 + '*' + x) + ')'
    cc1 = '(' + c_wolfram(k1 + '*' + x + '+' + x + '*f(' + x + ')*' + k2 + '-' + r + '*' + r + '*' + k2) + ')'

    #print(a1, b1, cc1)

    D = '(' + c_wolfram(b1 + '*' + b1 + '-4*' + a1 + '*' + cc1) + ')'
    x = c_wolfram('(-' + b1 + '+(' + D + '**0.5))/(2*' + a1 + ')')
    c_ans[aa[0]] = [x, 0]
    c_label.append([aa[0], x])

    f = open('c_clear.txt', 'w+')
    f.write(str(len(c_ans)) + '\n')
    for i in c_ans:
        f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
    f.close()

    if len(c_label) - c_a * (col - 1) < col:
        if len(x) >= 20:
            x = '...'
        c_new_val(aa[0], x, len(c_label) - c_a * (col - 1))
    else:
        pass
    # print(c_ans)

    if D != '(0)':
        x = c_wolfram('(-' + b1 + '-(' + D + '**0.5))/(2*' + a1 + ')')
        c_ans[aa[1]] = [x, 0]
        c_label.append([aa[1], x])

        f = open('c_clear.txt', 'w+')
        f.write(str(len(c_ans)) + '\n')
        for i in c_ans:
            f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
        f.close()

        if len(c_label) - c_a * (col - 1) < col:
            if len(x) >= 20:
                x = '...'
            c_new_val(aa[1], x, len(c_label) - c_a * (col - 1))
        else:
            pass
    print(c_ans)


mas = []


class new_randd(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название точки и названия её координат",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название",
                        id = 'name',
                    ),
                    MDTextField(
                        hint_text="Координата X",
                        id = 'x',
                    ),
                    MDTextField(
                        hint_text="Координата Y",
                        id = 'y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release = self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        #mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text])

        new_rand(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])
        #print(mas)

        self.dialog.dismiss()

class d_middle(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название новой точки и 2 названия между которыми надо взять середину",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название новой",
                        id='name0',
                    ),
                    MDTextField(
                        hint_text="Название старой",
                        id='name1',
                    ),
                    MDTextField(
                        hint_text="Название другой старой",
                        id='name2',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        ggg = another_input([self.dialog.content_cls.ids.name1.text,
                 self.dialog.content_cls.ids.name2.text])
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        middle(self.dialog.content_cls.ids.name0.text, ggg[0], ggg[1])
        # print(mas)

        self.dialog.dismiss()

class d_new_line(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название отрезка и названия 2 точек - концов отрезка",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название отрезка",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Точка 1",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка 2",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                 self.dialog.content_cls.ids.y.text])

        new_line(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])
        # print(mas)

        self.dialog.dismiss()

class d_peres_line(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название пересечения и названия 2 прямых",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название пересечения",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Прямая 1",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Прямая 2",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text])

        peres_line(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])
        # print(mas)

        self.dialog.dismiss()

class d_new_circle(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название окружности, центр и радиус",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название окружности",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Центр",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Радиус",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text])

        #print(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1], 'ttt')

        new_circle(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])
        # print(mas)

        self.dialog.dismiss()

class d_peres_circle_line(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите 2 названия пересечений, окружность и прямую",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Названия пересечений",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Окружность",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Прямая",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text])

        # print(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1], 'ttt')

        peres_circle_line(two_names(self.dialog.content_cls.ids.name.text), ggg[0], ggg[1])
        # print(mas)

        self.dialog.dismiss()

class d_peres_circles(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите 2 названия пересечений и 2 окружности",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Названия пересечений",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Окружность 1",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Окружность 2",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text])

        # print(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1], 'ttt')

        peres_circles(two_names(self.dialog.content_cls.ids.name.text), ggg[0], ggg[1])
        # print(mas)

        self.dialog.dismiss()

class d_bis(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название основания биссектрисы и 3 точки",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название основания",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Отсюда опускается биссектриса",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка 2",
                        id='y',
                    ),
                    MDTextField(
                        hint_text="Точка 3",
                        id='z',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="280dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text,
                             self.dialog.content_cls.ids.z.text])

        # print(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1], 'ttt')

        bis(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1], ggg[2])
        # print(mas)

        self.dialog.dismiss()

class d_new_par(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название новой прямой, название старой прямой и название точки где строится параллельная прямая",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название новой прямой",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Прямая",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text])

        # print(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1], 'ttt')

        new_par(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])
        # print(mas)

        self.dialog.dismiss()

class d_perpend(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название новой прямой, название старой прямой и название точки откуда строится перпендикулярная прямая",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название новой прямой",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Прямая",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text])

        # print(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1], 'ttt')

        perpend(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])
        # print(mas)

        self.dialog.dismiss()

class d_cas(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите названия 2 точек касания, окружность и точку откуда опускаются касательные",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название 2 точек касания",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Окружность",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        '''
        print('ggg')
        print(self.dialog.content_cls.ids.name.text)
        print(self.dialog.content_cls.ids.x.text)
        print(self.dialog.content_cls.ids.y.text)
        '''
        # mas = [self.dialog.content_cls.ids.name.text, self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text]
        ggg = another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text])

        # print(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1], 'ttt')

        cas(two_names(self.dialog.content_cls.ids.name.text), ggg[0], ggg[1])
        # print(mas)

        self.dialog.dismiss()

class d_clear_all(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Вы точно хотите всё удалить?",
                type="custom",
                pos_hint={'center_x': 0.5, 'center_y': 0.5},
                buttons=[
                    MDFlatButton(
                        text="Да",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                    MDFlatButton(
                        text="Нет",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand2,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        global a
        a = 0
        d_ans.clear()
        d_label.clear()
        for i in range(14):
            new_val('', '', '', i + 1)
        f = open('clear.txt', 'w+')
        f.write('0\n')
        f.close()
        self.dialog.dismiss()

    def exit_new_rand2(self, *args):
        self.dialog.dismiss()

class d_clear_partially(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Вы точно хотите удалить?",
                type="custom",
                pos_hint={'center_x': 0.5, 'center_y': 0.5},
                buttons=[
                    MDFlatButton(
                        text="Выбрать объект (нажмите на название)",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.choose,
                    ),
                    MDFlatButton(
                        text="Нет",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit,
                    ),
                ],
            )
        self.dialog.open()

    def choose(self, *args):
        print("ttt")
        global used_del
        used_del = True
        self.dialog.dismiss()

    def exit(self, *args):
        self.dialog.dismiss()

class d_learn(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Вы можете вводить значения объектов например так: (a.x + b.y, (2 + l.l) ^ 2), где a, b - точки, а l - отрезок. Более подробно об этом можно прочитать в документации",
                type="custom",
                pos_hint={'center_x': 0.5, 'center_y': 0.5},
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        self.dialog.dismiss()

class c_learn(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Сопряжённое a обозначается f(a)",
                type="custom",
                pos_hint={'center_x': 0.5, 'center_y': 0.5},
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        self.dialog.dismiss()

class c_clear_all(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Вы точно хотите всё удалить?",
                type="custom",
                pos_hint={'center_x': 0.5, 'center_y': 0.5},
                buttons=[
                    MDFlatButton(
                        text="Да",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                    MDFlatButton(
                        text="Нет",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand2,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        global a
        a = 0
        c_ans.clear()
        c_label.clear()
        for i in range(14):
            c_new_val('', '', i + 1)
        f = open('c_clear.txt', 'w+')
        f.write('0\n')
        f.close()
        f = open('c_sopr.txt', 'w+')
        f.write('0\n')
        f.close()
        self.dialog.dismiss()

    def exit_new_rand2(self, *args):
        self.dialog.dismiss()


class c_clear_partially(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Вы точно хотите удалить?",
                type="custom",
                pos_hint={'center_x': 0.5, 'center_y': 0.5},
                buttons=[
                    MDFlatButton(
                        text="Выбрать объект (нажмите на название)",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.choose,
                    ),
                    MDFlatButton(
                        text="Нет",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit,
                    ),
                ],
            )
        self.dialog.open()

    def choose(self, *args):
        print("ttt")
        global used_del
        used_del = True
        self.dialog.dismiss()

    def exit(self, *args):
        self.dialog.dismiss()


class c_new_rand(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название точки её координаты",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название",
                        id = 'name',
                    ),
                    MDTextField(
                        hint_text="Координата",
                        id = 'x',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="120dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release = self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text])

        C_new_rand(self.dialog.content_cls.ids.name.text, ggg[0])

        self.dialog.dismiss()

class C_sopr(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название точки её значение сопряжённого",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Сопряжённое",
                        id='x',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="120dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text])

        sopr(self.dialog.content_cls.ids.name.text, ggg[0])

        self.dialog.dismiss()

class C_middle(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название середины и названия 2 точек",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Середина",
                        id = 'name',
                    ),
                    MDTextField(
                        hint_text="Точка 1",
                        id = 'x',
                    ),
                    MDTextField(
                        hint_text="Точка 2",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release = self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text])

        c_middle(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])

        self.dialog.dismiss()

class C_new_line(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название отрезка и 2 его точки",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название отрезка",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Точка 1",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка 2",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text])

        c_new_line(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])

        self.dialog.dismiss()

class C_peres_lines(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название пересечения и 2 прямые",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название пересечения",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Прямая 1",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Прямая 2",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text])

        c_peres_lines(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])

        self.dialog.dismiss()

class C_new_circle(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название окружности, центр и радиус",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название окружности",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Центр",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Радиус",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text])

        c_new_circle(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])

        self.dialog.dismiss()

class C_peres_circle_line(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите 2 названия пересечений, окружность и прямую",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="2 названия пересечений",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Окружность",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Прямая",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text])

        c_peres_circle_line(two_names(self.dialog.content_cls.ids.name.text), ggg[0], ggg[1])

        self.dialog.dismiss()

class C_peres_circles(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите 2 названия пересечений и 2 окружности",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="2 названия пересечений",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Окружность 1",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Окружность 2",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text])

        c_peres_circles(two_names(self.dialog.content_cls.ids.name.text), ggg[0], ggg[1])

        self.dialog.dismiss()

class C_bis(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название основания биссектрисы и 3 точки",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название основания",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Отсюда опускается биссектриса",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка 2",
                        id='y',
                    ),
                    MDTextField(
                        hint_text="Точка 3",
                        id='z',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="280dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text,
                             self.dialog.content_cls.ids.y.text,
                             self.dialog.content_cls.ids.z.text])

        c_bis(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1], ggg[2])

        self.dialog.dismiss()

class C_paral(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название параллельной прямой, прямую и точку, где она проходит",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название новой прямой",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Прямая",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text])

        c_paral(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])

        self.dialog.dismiss()

class C_perpend(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название прямой, прямую и точку где проходит прямая",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Название прямой",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Прямая",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text])

        c_perpend(self.dialog.content_cls.ids.name.text, ggg[0], ggg[1])

        self.dialog.dismiss()

class C_cas(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return (
            MDFloatLayout(
                MDFlatButton(
                    text="ALERT DIALOG",
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    on_release=self.show_confirmation_dialog,
                )
            )
        )

    def show_confirmation_dialog(self, *args):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Введите название 2 точек касания, окружность и точку",
                type="custom",
                pos_hint={'center_x': 0.5, 'top': 1},
                content_cls=MDBoxLayout(
                    MDTextField(
                        hint_text="Точки касания",
                        id='name',
                    ),
                    MDTextField(
                        hint_text="Окружность",
                        id='x',
                    ),
                    MDTextField(
                        hint_text="Точка",
                        id='y',
                    ),
                    orientation="vertical",
                    spacing="12dp",
                    size_hint_y=None,
                    height="200dp",
                ),
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=self.exit_new_rand,
                    ),
                ],
            )
        self.dialog.open()

    def exit_new_rand(self, *args):
        ggg = c_another_input([self.dialog.content_cls.ids.x.text, self.dialog.content_cls.ids.y.text])

        c_cas(two_names(self.dialog.content_cls.ids.name.text), ggg[0], ggg[1])

        self.dialog.dismiss()



flag = False
ind = ''

btn_copy = 0

ans_copy = ''

class d_copy(FloatLayout):
    def build(self):
        pass
    def copy_text(self):
        Clipboard.copy(ans_copy)
    def ww(self):
        return w
    def hh(self):
        return h

c_all_text = ''
c_copy_text_x = ''

class all(FloatLayout):
    def all_text(self):
        global c_all_text
        return c_all_text
    def copy_text(self):
        Clipboard.copy(c_copy_text_x)
    def ggg(self):
        self.remove_widget(self.ids['text'])
        self.remove_widget(self.ids['button1'])
        self.remove_widget(self.ids['copy'])
    def ww(self):
        return w
    def hh(self):
        return h

class d1(BoxLayout):
    def build(self):
        global d1_self
        d1_self = self
        return d1()

    def ggg(self):
        global d1_self, flag, ind
        d1_self = self
        if not flag:
            global d_label, d_ans
            global box
            #d_label = []
            #d_ans = {}
            self.clear_widgets()
            box.clear_widgets()
            box.add_widget(start())
        else:
            flag = False
            print(ind)
            self.ids[ind].size_hint = (0.45 - 0.0015, 0.95 / 15 / 2 - 0.002)
            if ind[1] == '4':
                self.ids[ind].pos_hint = {'x': 0.1 + 0.002, 'y': 0.95 / 15 * (15 - int(ind[2:])) + 0.002}
            else:
                self.ids[ind].pos_hint = {'x': 0.1 + 0.002, 'y': 0.95 / 15 * (15 - int(ind[2:])) + 0.002 + 0.95 / 30}
            ind = ind[0] + ind[1] + ind[1] + ind[2:]
            self.ids[ind].size_hint = (0.45 - 0.0015, 0.95 / 15 / 2 - 0.002)
            if ind[1] == '4':
                self.ids[ind].pos_hint = {'x': 0.1 + 0.002, 'y': 0.95 / 15 * (15 - int(ind[3:])) + 0.002}
            else:
                self.ids[ind].pos_hint = {'x': 0.1 + 0.002, 'y': 0.95 / 15 * (15 - int(ind[3:])) + 0.002 + 0.95 / 30}
            self.ids[ind].text = ''
            n = 1
            for i in range(a * (col - 1), min(len(d_label), a * (col - 1) + 14)):
                aa = d_label[i][0]
                x = d_label[i][1]
                y = d_label[i][2]
                if (len(x) >= 20):
                    x = '...'
                if (len(y) >= 20):
                    y = '...'
                new_val(aa, x, y, n)
                n += 1
            #print(type(btn_copy))
            box.remove_widget(btn_copy)

    def new_rand(self):
        global d1_self
        d1_self = self
        new_randd().show_confirmation_dialog()
        #print(mas)
    def middle(self):
        global d1_self
        d1_self = self
        d_middle().show_confirmation_dialog()
    def new_line(self):
        global d1_self
        d1_self = self
        d_new_line().show_confirmation_dialog()
    def peres_line(self):
        global d1_self
        d1_self = self
        d_peres_line().show_confirmation_dialog()
    def new_circle(self):
        global d1_self
        d1_self = self
        d_new_circle().show_confirmation_dialog()
    def peres_circle_line(self):
        global d1_self
        d1_self = self
        d_peres_circle_line().show_confirmation_dialog()
    def peres_circles(self):
        global d1_self
        d1_self = self
        d_peres_circles().show_confirmation_dialog()
    def bis(self):
        global d1_self
        d1_self = self
        d_bis().show_confirmation_dialog()
    def new_par(self):
        global d1_self
        d1_self = self
        d_new_par().show_confirmation_dialog()
    def perpend(self):
        global d1_self
        d1_self = self
        d_perpend().show_confirmation_dialog()
    def cas(self):
        global d1_self
        d1_self = self
        d_cas().show_confirmation_dialog()

    def left0(self):
        global d1_self
        d1_self = self
        global a
        if len(d_label) - a * (col - 1) >= col:
            n = 1
            a += 1
            for i in range(14):
                new_val('', '', '', i + 1)
            for i in range((col - 1) * a, min(len(d_label), (col - 1) * a + col - 1)):
                aa = d_label[i][0]
                x = d_label[i][1]
                y = d_label[i][2]
                if (len(x) >= 20):
                    x = '...'
                if (len(y) >= 20):
                    y = '...'
                new_val(aa, x, y, n)
                #print(d_label[i])
                n += 1
    def right0(self):
        global d1_self
        d1_self = self
        global a
        if a > 0:
            n = 1
            a -= 1
            for i in range(14):
                new_val('', '', '', i + 1)
            for i in range((col - 1) * a, min(len(d_label), (col - 1) * a + col - 1)):
                aa = d_label[i][0]
                x = d_label[i][1]
                y = d_label[i][2]
                if (len(x) >= 20):
                    x = '...'
                if (len(y) >= 20):
                    y = '...'
                new_val(aa, x, y, n)
                # print(d_label[i])
                n += 1

    def clear2(self, aaa):
        global d1_self
        d1_self = self
        print(aaa)
        global used_del
        if used_del:
            used_del = False
            '''
            d1_self.ids[aaa].text = '';
            aaa = aaa[0] + chr(ord(aaa[1]) + 1) + aaa[2:]
            d1_self.ids[aaa].text = '';
            aaa = aaa[0] + chr(ord(aaa[1]) + 1) + aaa[2:]
            d1_self.ids[aaa].text = '';
            '''

            if d1_self.ids[aaa].text != '':
                del d_ans[d1_self.ids[aaa].text]

                global a
                a = 0
                for i in range(14):
                    new_val('', '', '', i + 1)

                f = open('clear.txt', 'w+')
                f.write(str(len(d_ans)) + '\n')
                for i in d_ans:
                    f.write(i + ' ' + ' '.join(d_ans[i][:len(d_ans[i]) - 1]) + ' ' + str(d_ans[i][-1]) + '\n')
                f.close()

                d_label.clear()

                for i in d_ans:
                    if len(d_ans[i]) == 4:
                        s_d_label = '(' + d_ans[i][0] + ',' + d_ans[i][1] + ')'
                        s_d_label2 = d_ans[i][2]
                        d_label.append([i, s_d_label, s_d_label2])
                    else:
                        s_d_label = d_ans[i][0]
                        s_d_label2 = d_ans[i][1]
                        d_label.append([i, s_d_label, s_d_label2])

                n = 1
                for i in range(a * (col - 1), min(len(d_label), a * (col - 1) + 14)):
                    aa = d_label[i][0]
                    x = d_label[i][1]
                    y = d_label[i][2]
                    if (len(x) >= 20):
                        x = '...'
                    if (len(y) >= 20):
                        y = '...'
                    new_val(aa, x, y, n)
                    n += 1

    def all(self, aaa):
        global btn_copy, ans_copy
        global d1_self, ind
        d1_self = self
        global flag
        if not flag:
            flag = True
            ind = aaa
            print('g')
            if aaa[1] == '4':
                x = 't3' + aaa[2:]
            else:
                x = 't2' + aaa[2:]
            #self.ids[a].text = self.ids[x].text

            flag2 = True

            if (x[1] == '3'):
                if len(d_label) <= int(x[2:]) - 1 + a * (col - 1):
                    flag2 = False
                else:
                    ans = d_label[int(x[2:]) - 1 + a * (col - 1)][2]
            else:
                if len(d_label) <= int(x[2:]) - 1 + a * (col - 1):
                    flag2 = False
                else:
                    ans = d_label[int(x[2:]) - 1 + a * (col - 1)][1]

            if (flag2):
                print(aaa, ans)
                for i in range(14):
                    new_val('', '', '', i + 1)

                y = 't' + aaa[1] + aaa[1] + aaa[2:]

                self.ids[y].text = ans
                count = 38
                if len(ans) > count:
                    char_width = w / count
                    wrapped_text = '\n'.join(wrap(ans, count))
                    self.ids[y].text = wrapped_text
                self.ids[y].size_hint = (1, 1)
                self.ids[y].pos_hint = {'x': 0, 'y': 0}
                self.ids[aaa].pos_hint = {'x': 0, 'y': 0}
                self.ids[aaa].size_hint = (1, 1)
                #pyperclip.copy(ans)
                ans_copy = ans
                btn_copy = d_copy()
                box.add_widget(btn_copy)
            else:
                flag = False
    def ww(self):
        return w
    def hh(self):
        return h
    def d_text(self):
        d_label2 = []
        for i in range(len(d_label)):
            d_label2.append([])
            for j in range(len(d_label[i])):
                d_label2[i].append(d_label[i][j])
        for i in range(14 - len(d_label)):
            d_label2.append(['', '', ''])
        for i in range(14):
            if len(d_label2[i][1]) >= 20:
                d_label2[i][1] = '...'
            if len(d_label2[i][2]) >= 20:
                d_label2[i][2] = '...'
        return d_label2
    def clear(self):
        global d1_self
        d1_self = self
        d_clear_all().show_confirmation_dialog()
    def partially_clear(self):
        global d1_self
        d1_self = self
        d_clear_partially().show_confirmation_dialog()

class c1(BoxLayout):
    def build(self):
        return c1()
    def ggg(self):
        global box
        self.clear_widgets()
        box.clear_widgets()
        box.add_widget(start())

    def new_rand(self):
        global c1_self
        c1_self = self
        c_new_rand().show_confirmation_dialog()
    def sopr(self):
        global c1_self
        c1_self = self
        C_sopr().show_confirmation_dialog()
    def middle(self):
        global c1_self
        c1_self = self
        C_middle().show_confirmation_dialog()
    def new_line(self):
        global c1_self
        c1_self = self
        C_new_line().show_confirmation_dialog()
    def peres_lines(self):
        global c1_self
        c1_self = self
        C_peres_lines().show_confirmation_dialog()
    def new_circle(self):
        global c1_self
        c1_self = self
        C_new_circle().show_confirmation_dialog()
    def peres_circle_line(self):
        global c1_self
        c1_self = self
        C_peres_circle_line().show_confirmation_dialog()
    def peres_circles(self):
        global c1_self
        c1_self = self
        C_peres_circles().show_confirmation_dialog()
    def bis(self):
        global c1_self
        c1_self = self
        C_bis().show_confirmation_dialog()
    def paral(self):
        global c1_self
        c1_self = self
        C_paral().show_confirmation_dialog()
    def perpend(self):
        global c1_self
        c1_self = self
        C_perpend().show_confirmation_dialog()
    def cas(self):
        global c1_self
        c1_self = self
        C_cas().show_confirmation_dialog()

    def c_clear(self):
        global c1_self
        c1_self = self
        c_clear_all().show_confirmation_dialog()
    def partially_clear(self):
        global c1_self
        c1_self = self
        c_clear_partially().show_confirmation_dialog()

    def right0(self):
        global c1_self, c_a
        c1_self = self
        if len(c_label) >= c_a * (col - 1) + col:
            c_a += 1
            for i in range(14):
                c_new_val('', '', i + 1)
            n = 1
            for i in range((col - 1) * c_a, min(len(c_label), (col - 1) * c_a + col - 1)):
                aa = c_label[i][0]
                x = c_label[i][1]
                if len(x) >= 20:
                    x = '...'
                c_new_val(aa, x, n)
                n += 1
    def left0(self):
        global c1_self, c_a
        c1_self = self
        if c_a > 0:
            n = 1
            c_a -= 1
            for i in range(14):
                c_new_val('', '', i + 1)
            for i in range((col - 1) * c_a, min(len(c_label), (col - 1) * c_a + col - 1)):
                aa = c_label[i][0]
                x = c_label[i][1]
                if len(x) >= 20:
                    x = '...'
                c_new_val(aa, x, n)
                n += 1
    def all(self, n):
        global c1_self
        c1_self = self
        global c_copy_text_x
        if self.ids['t2' + str(n)].text != '':
            c_copy_text_x = c_label[c_a * (col - 1) + n - 1][1]

            for i in range(14):
                c_new_val('', '', i + 1)

            count = 38
            char_width = w / count
            wrapped_text = '\n'.join(wrap(c_copy_text_x, count))


            global c_all_text
            c_all_text = wrapped_text

            box.add_widget(all())

            n = 1
            for i in range(c_a * (col - 1), min(len(c_label), c_a * (col - 1) + 14)):
                aa = c_label[i][0]
                x = c_label[i][1]
                if (len(x) >= 20):
                    x = '...'
                c_new_val(aa, x, n)
                n += 1
    def ww(self):
        return w
    def hh(self):
        return h
    def c_text(self):
        c_label2 = []
        for i in range(len(c_label)):
            c_label2.append([])
            for j in range(len(c_label[i])):
                c_label2[i].append(c_label[i][j])

        for i in range(14 - len(c_label)):
            c_label2.append(['', ''])
        for i in range(14):
            if len(c_label2[i][1]) >= 20:
                c_label2[i][1] = '...'
        return c_label2

    def clear2(self, aaa):
        global c1_self
        c1_self = self
        print(aaa)
        global used_del
        if used_del:
            used_del = False
            '''
            d1_self.ids[aaa].text = '';
            aaa = aaa[0] + chr(ord(aaa[1]) + 1) + aaa[2:]
            d1_self.ids[aaa].text = '';
            aaa = aaa[0] + chr(ord(aaa[1]) + 1) + aaa[2:]
            d1_self.ids[aaa].text = '';
            '''

            if c1_self.ids[aaa].text != '':
                del c_ans[c1_self.ids[aaa].text]
                if c1_self.ids[aaa].text in c_sopr:
                    del c_sopr[c1_self.ids[aaa].text]

                #print(c_sopr, " rrr")

                global c_a
                c_a = 0
                for i in range(14):
                    c_new_val('', '', i + 1)

                f = open('c_clear.txt', 'w+')
                f.write(str(len(c_ans)) + '\n')
                for i in c_ans:
                    f.write(i + ' ' + ' '.join(c_ans[i][:len(c_ans[i]) - 1]) + ' ' + str(c_ans[i][-1]) + '\n')
                f.close()

                f = open('c_sopr.txt', 'w+')
                f.write(str(len(c_sopr)) + '\n')
                for i in c_sopr:
                    f.write(i + ' ' + ' '.join(c_sopr[i]) + '\n')
                f.close()

                c_label.clear()



                f = open('c_clear.txt', 'r')
                s = f.read()
                f.close()
                s = s.split('\n')

                #print(s)
                #print(c_ans)

                c_label.clear()
                for i in range(1, int(s[0]) + 1):
                    s[i] = s[i].split()
                for i in c_ans:
                    if len(c_ans[i]) == 3:
                        s_c_label = '(' + c_ans[i][0] + ',' + c_ans[i][1] + ')'
                        c_label.append([i, s_c_label])
                    elif len(c_ans[i]) == 7:
                        s_c_label = '(' + c_ans[i][0] + ',' + c_ans[i][1] + ',' + c_ans[i][2] + ')'
                        c_label.append([i, s_c_label])
                    else:
                        s_c_label = c_ans[i][0]
                        c_label.append([i, s_c_label])

                #print(c_label)

                n = 1
                for i in range(c_a * (col - 1), min(len(c_label), c_a * (col - 1) + 14)):
                    aa = c_label[i][0]
                    x = c_label[i][1]
                    if (len(x) >= 20):
                        x = '...'
                    c_new_val(aa, x, n)
                    n += 1


information_text_obnovlenia = '''


Добавлены функции: "Пересечь две окружности", "Биссектриса", "Касательная", "Параллельная прямая", "Перпендикулярная прямая"
Исправлен баг в упрощении в комплах
Исправлен баг с созданием некорректных имён и свойств (приложение больше не вылетает)

Добавлены функции: "Пересечь прямые", "Добавить окружность", "Пересечь окружность и прямую"

Добавлена кнопка "Добавить отрезок"
Исправлена ошибка в дизайне
Исправлен баг с сохранением в комплах
Исправлены недочёты, связанные с тем, что программа вылетала при вводе неадекватного имени объекта

Комплексные числа начали работать корректно

Исправлена неточность с тем, что при пересечении окружностей длина координат могла вылезти за длину ячейки
Исправлена неточность с пересечением окружностей. Раньше могла создаться точка, например, с координатой (1)

Теперь можно создавать сколько угодно точек и просматривать их все, используя кнопки перемоток. Также теперь все объекты автоматически сохраняются, и их можно удалить кнопкой очистки. А также теперь можно брать середину и задавать значение сопряжённого
Исправлен баг с показом координат в отдельном окне в комплексных числах
Исправлен баг с пересечением прямых в декартах
Исправлены 2 бага, связанные с открытием сохранённых объектов

В комплексных числах стал возможен ввод выражениями, также как и в декартах. Теперь можно посмотреть свойства на отдельном экране и можно их скопировать

Изменена функция очистки. Теперь надо подтвердить, что вы хотите всё удалить.
Добавлены советы к использованию приложения, которые появляются при первом счёте в декартах и комплах.
Улучшено упрощение
Исправлен баг, связанный с функцией очистки
Изменено расположение подтверждения об удалении всех объектов и их свойств

Добавлена функция очистки. Теперь при выходе из приложения объекты и их свойства не удаляются. Чтобы их удалить, надо нажать на кнопку очистки.
Исправлена неточность в функции "Добавить отрезок". Раньше эта функция ставила лишние скобки у свойств объекта.

Добавлена функция копирования свойства в буфер обмена
Изменён дизайн приложения

Добавлена функция "Касательная"
Исправлен баг в дизайне

Добавлена функция "Биссектриса"
Исправлен баг, связанный с упрощением многочленов

Изменён дизайн приложения

Появилась мобильная версия приложения, добавлены функции "Параллельная прямая", "Перпендикулярная прямая"

Изменён дизайн приложения, улучшена функция упрощения

Добавлены функции: "Добавить окружность", "Пересечь окружность и прямую", "Пересечь две окружности"
Изменения: теперь для ввода нескольких имён надо вводить их через запятую
Исправлен баг, связанный с тем, что при операции с выражением, выражение не бралось в скобки

Теперь при создании объекта можно указывать его свойства, используя выражения

Добавлены функции "Добавить отрезок", "Пересечь прямые"

Теперь можно задавать объекты, используя шаблон: (объект.свойство объекта, ...). При создании объекта теперь можно также указать выражение.
Исправления: теперь функция перемотки текста в разделе "Обновления" работает правильно

Сделана кнопка "Информация". Теперь появились разделы "Документация" и "Обновления"

Сделана первая рабочая версия программы. Появилась возможность создания новых точек, взятия середины, возможность создавать любое количество точек, возможность просмотра координаты точки на отдельном экране
'''
information_text_documentational = '''


1. Начало
При загрузке приложения вы видите экран загрузки. Потом вы видите окно, состоящее из трёх кнопок: "Считать в кордах", "Считать в комплах" и кнопка "Информация"
    1.1 Кнопка "Считать в кордах"
        1.1.1 Кнопка закрыть
            Кнопка возвращает вас к исходному окну приложения
        1.1.2 Добавить точку
            У вас появляется окно, куда вы должны ввести имя новой точки и её координаты. Если объект с таким именем уже есть, то приложение не создаст новую точку. Если создается объект с новым именем, тогда это будет отображено в левой части экрана. При создании имён объектов могут быть использованы заглавные и строчные буквы как русского, так и английского алфавитов, цифры. При этом на первом месте имени не может стоять цифра. Свойства объекта не должно состоять только из от пробелов. При несоблюдении этих условий программа не создаст новый объект.
        1.1.3 Кнопки перемоток
            Если вы создали более 14-ти объектов, то при нажатии на одну из этих кнопок вы просматриваете объекты, которые были сделаны раньше/позже.
        1.1.4 Взять середину между двумя точками
            Необходимо заполнить поля: ввести имя новой точки и имена двух старых точек, между которыми будет взята середина. Как заполнять поля, указано в пункте 2
        1.1.5 Кнопки просмотра координат
            Если для написания свойств объекта использовно >= 20 символов, то вместо них будет написано "...". При нажатии на какое-либо свойство, открывается окно, в котором будет кнопка "Закрыть", которая возвращает вас к пункту 1.1, кнопка "Копировать", которая скопирует свойство в буфер обмена, а также будет полное написание этого свойства. Это было сделано, чтобы длинное написание свойства тоже можно было посмотреть. Это окно вмещает примерно 1200 символов
        1.1.6 Добавить отрезок
            Для построения отрезка надо ввести название нового отрезка и две точки, которые будут границами этого отрезка. Он построит отрезок от одной до другой точки, а в левой части экрана будут указаны его свойства k и b.
        1.1.7 Персечь прямые
            Надо ввести название пересечения и ввести две прямые. Если вводить, используя метод (..., ...), то достаточно ввести только (k, b)
        1.1.8 Добавить окружность
            Надо ввести название новой окружности, центр и радиус
        1.1.9 Пересечь окружность и прямую
            Надо ввести два названия пересечений, окружность и прямую. Если вводить прямую, используя (...) то достаточно ввести (k, b). Если у окружности будет два пересечения, то создадутся две точки. Если окружность и прямая пересекаются только в одной точке, тогда создастся только одна точка с указанием имени, которое вы ввели первым
        1.1.10 Пересечь две окружности
            Надо ввести два названия пересечений и две окружности. Всё будет аналогично пункту 1.1.9
        1.1.11 Биссектриса
            Надо ввести основание биссектрисы, потом точку, откуда она опускается, затем остальные две точки.
        1.1.12 Параллельная прямая
            Надо ввести имя новой прямой, старую прямую (достаточно вводить k) и точку, откуда эта прямая будет построена. У новой прямой все параметры, кроме k, b будут равны 0
        1.1.13 Перпендикулярная прямая
            Надо ввести имя новой прямой, старую прямую (достаточно вводить k) и точку, откуда эта прямая будет построена. У новой прямой все параметры, кроме k, b будут равны 0
        1.1.14 Касательная
            Надо ввести имя двух точек касания, окружность и точку, откуда опускаются касательные
        1.1.15 Кнопка очистки
            Будут очищены объекты и их свойства
    1.2 Кнопка "Считать в комплах"
        1.2.1 Кнопка закрыть
            Кнопка возвращает вас к исходному окну приложения
        1.2.2 Добавить точку
            Надо ввести название точки и её координаты. Всё будет аналогично счёту в кордах
        1.2.3 Значение сопряжённого
            Можно ввести точку и значение сопряжённого. После этого везде, где использовалось f, произойдёт замена на то значение, которое вы указали
        1.2.4 Кнопки просмотра координат
            Если для написания свойства объекта использовано >= 20 символов, то вместо них будет написано "...". Если вы нажмёте на какое-то свойство, то откроется окно, где будет кнопка "закрыть", которая возвращает вас к 1.1, кнопка "копировать", которая скопирует свойство в буфер обмена, а также будет текст, где будет написано это свойство. Это было сделано, чтобы длинные написания свойств тоже можно было посмотреть. Это окно вмещает примерно 1200 символов
        1.2.5 Кнопка очистки
            Аналогично кордам
        1.2.6 Взять середину
            Аналогично кордам
        1.2.7 Добавить отрезок
            Аналогично кордам
        1.2.8 Пересечь прямые
            Аналогично кордам
        1.2.9 Добавить окружность
            Аналогично кордам
        1.2.10 Пересечь окружность и прямую
            Аналогично кордам за исключением того, что пересечение обязательно должно быть
        1.2.11 Пересечь две окружности
            Аналогично кордам за исключением того, что пересечение обязательно должно быть
        1.2.12 Биссектриса
            Аналогично кордам
        1.2.13 Параллельная прямая
            Аналогично кордам
        1.2.14 Перпендикулярная прямая
            Аналогично кордам
        1.2.15 Касательная
            Аналогично кордам
        1.2.16 Кнопки перемоток
            Аналогично кордам
    1.3 Кнопка "Информация"
        1.3.1 Кнопка закрыть
            Кнопка возвращает вас к исходному окну приложения
        1.3.2 Кнопка "Обновления"
            При нажатии на экране будут показаны время обновлений, и изменения, которые произошли
        1.3.3 Кнопка "Документация"
            Будет показана документация к этому приложению

2. Заполнение полей
    2.1 Заполнение нового имени
        Вы просто должны ввести имя нового объекта. Если просят ввести несколько имён, то их надо вводить через ","
    2.2 Заполнение имён старых объектов
        Вы можете ввести либо имя старого объекта, либо строку вида (..., ...).
        Вместо "..." вы можете указать либо какую-то строку, которая будет являться свойством для этого объекта, либо какое-то выражение, в котором могут присутствовать имя объекта.свойство объекта для всех объектов, которые уже добавлены. Если вводить таким методом, то нужно указать все свойства объекта, который вы вводите, если по этому поводу ничего не сказано в документации в пункте 1.
        В кордах:
            У точек есть свойства: x (координата по X), y (координата по Y)
            У отрезков есть свойства: k (старший коэффициент отрезка), b (младший), x1 (первая точка по X), y1 (первая точка по Y), x2 (вторая по X), y2 (вторая по Y), l (длина отрезка)
            У окружности есть свойства: center_x (центр окружности по X), center_y (по Y), r (радиус)
        В комплах:
            У точек нет свойств, но их можно просто указать в выражении
            У отрезков есть свойства: k1, k2, k3 (в уравнении a * k1 + f(a) * k2 + k3 = 0), a1 (первая точка), a2 (вторая точка), l (длина)
            У окружности есть свойства: center, r
'''

class information_t2(BoxLayout):
    def build(self):
        pass
    def ggg(self):
        print('g')
        self.clear_widgets()
        box.clear_widgets()
        box.add_widget(start())
    def update(self, aa):
        if aa == 0:
            box.clear_widgets()
            box.add_widget(information_t1())
    def text(self):
        return information_text_documentational
    def ww(self):
        return w
    def hh(self):
        return h

class information_t1(BoxLayout):
    def build(self):
        pass
    def ggg(self):
        print('g')
        self.clear_widgets()
        box.clear_widgets()
        box.add_widget(start())
    def update(self, aa):
        if aa == 1:
            box.clear_widgets()
            box.add_widget(information_t2())
    def text(self):
        return information_text_obnovlenia
    def ww(self):
        return w
    def hh(self):
        return h

class start(BoxLayout):
    def build(self):
        return start()
    def d(self):
        self.clear_widgets()
        box.clear_widgets()
        global a
        a = 0
        f = open('clear.txt', 'r')
        s = f.read()
        f.close()
        s = s.split('\n')
        #print(s)
        d_ans.clear()
        d_label.clear()
        for i in range(1, int(s[0]) + 1):
            s[i] = s[i].split()
            d_ans[s[i][0]] = s[i][1:len(s[i]) - 1] + [int(s[i][-1])]
        for i in d_ans:
            if len(d_ans[i]) == 4:
                s_d_label = '(' + d_ans[i][0] + ',' + d_ans[i][1] + ')'
                s_d_label2 = d_ans[i][2]
                d_label.append([i, s_d_label, s_d_label2])
            else:
                s_d_label = d_ans[i][0]
                s_d_label2 = d_ans[i][1]
                d_label.append([i, s_d_label, s_d_label2])

        print(d_ans)
        print(d_label)

        f = open('d_learn.txt', 'r')
        ggg = f.read()
        f.close()
        f = open('d_learn.txt', 'w+')
        f.write('1')
        f.close()

        if ggg[0] == '0':
            d_learn().show_confirmation_dialog()


        box.add_widget(d1())
    def c(self):
        self.clear_widgets()
        box.clear_widgets()

        global c_a
        c_a = 0
        f = open('c_clear.txt', 'r')
        s = f.read()
        f.close()
        s = s.split('\n')
        # print(s)
        c_ans.clear()
        c_label.clear()
        for i in range(1, int(s[0]) + 1):
            s[i] = s[i].split()
            c_ans[s[i][0]] = s[i][1:len(s[i]) - 1] + [int(s[i][-1])]
        for i in c_ans:
            if len(c_ans[i]) == 3:
                s_c_label = '(' + c_ans[i][0] + ',' + c_ans[i][1] + ')'
                c_label.append([i, s_c_label])
            elif len(c_ans[i]) == 7:
                s_c_label = '(' + c_ans[i][0] + ',' + c_ans[i][1] + ',' + c_ans[i][2] + ')'
                c_label.append([i, s_c_label])
            else:
                s_c_label = c_ans[i][0]
                c_label.append([i, s_c_label])

        f = open('c_sopr.txt', 'r')
        s = f.read()
        f.close()
        c_sopr.clear()
        s = s.split('\n')
        for i in range(int(s[0])):
            rrr = s[i + 1].split()
            c_sopr[rrr[0]] = rrr[1]

        box.add_widget(c1())

        print(c_ans)
        print(c_label)
        print(c_sopr)

        f = open('c_learn.txt', 'r')
        ggg = f.read()
        f.close()
        f = open('c_learn.txt', 'w+')
        f.write('1')
        f.close()
        if ggg[0] == '0':
            c_learn().show_confirmation_dialog()

    def information(self):
        self.clear_widgets()
        box.clear_widgets()
        box.add_widget(information_t1())
    def ww(self):
        return w
    def hh(self):
        return h

class start0(BoxLayout):
    pass

def start00(dt):
    box.clear_widgets()
    box.add_widget(start())

class MyApp(App):
    def build(self):
        box.add_widget(start0())
        Clock.schedule_once(start00, 0)
        return box

if __name__ == '__main__':
    MyApp().run()
