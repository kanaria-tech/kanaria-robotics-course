import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # ---- main part. A comment says on which slide a formula stands
        'wh': r'\ca{E}=\cs{U}\cdot\ct{Q}',  # A5.3 Volts, ampere-hours, watt-hours
        'whn': r'\cs{11.1\,\text{V}}\cdot\ct{1.8\,\text{Ah}}=\ca{20\,\text{Wh}}',
        'run': r't=\frac{\ca{E}}{\cs{P}}',  # A5.3 How long will it run
        'runn': r'\frac{\ca{36\,\text{Wh}}}{\cs{66\,\text{W}}}=0.55\,\text{h}=33\,\text{min}',
        'sag': r'\cs{U}=U_0-\ca{I}\,R',  # A5.3 A large current pushes the voltage down
        'epm': r'\frac{\ca{E}}{d}=\frac{P}{v}',  # A5.3 What does one kilometre cost
        'epmn': r'\frac{66.3\,\text{W}}{1\,\text{m/s}\cdot 3.6}=\ca{18.4\,\tfrac{\text{Wh}}{\text{km}}}',
        'way': r'\ca{E}=\frac{P\,d}{3600\,v}',  # A5.3 Plan the way home
        'pad': r'\ca{F}=v\,\sqrt{\cs{k}\,m}',  # A5.4 Slower, lighter, softer
        'heat': r'\ca{\Delta T}=P\cdot\cs{R_{\text{th}}}',  # A5.4 How hot will it get
        'iner': r'\ca{I}=\tfrac{1}{6}\,m\,\cs{a}^{2}',  # A5.6 How hard is it to turn
        'inern': r'\tfrac{1}{6}\cdot 1\,\text{kg}\cdot(0.1\,\text{m})^2=\ca{0.0017\,\text{kg}\,\text{m}^2}',
        # ---- go deeper
        'g11u': r'\cs{U}=U_0-\ca{I\,R_0}-\ct{U_1},\qquad \dot{U}_1=\frac{I}{C_1}-\frac{U_1}{R_1C_1}',
        'g11p': r'\ca{P_{\max}}=\frac{U_0^2}{4\,R_0}',
        'g11r': r'R=-\frac{\Delta U}{\Delta I}=\frac{24.6-23.1}{14-2}=\ca{125\,\text{m}\Omega}',
        'g12c': r'\cs{z_{k}}=z_{k-1}-\frac{I_k\,\Delta t}{Q}',
        'g12k': r'\cs{z_k}\leftarrow z_k+\ca{K}\,\bigl(U_{\text{measured}}-U_{\text{model}}(z_k)\bigr)',
        'g13w': r'\cs{W}(s)=\frac{T_r\,s}{T_r\,s+t_c(s)+t_w}',
        'g14t': r'\ca{\Delta T}=\frac{E}{m\,c}=\frac{58\,\text{kJ}}{0.07\,\text{kg}\cdot 1\,\tfrac{\text{kJ}}{\text{kg}\,\text{K}}}\approx 830\,\text{K}',
        'g15c': r'\ca{C}=\frac{2\,P\,t}{U_1^2-U_2^2}',
        'g15i': r'\ca{I}=\frac{42\,\text{V}}{0.075\,\Omega+0.010\,\Omega}\approx 490\,\text{A}',
        'g16e': r'\frac{\ca{E}}{d}=\frac{P_0}{v}+\frac{c_r\,m\,g+k\,v^2}{\eta}',
        'g16v': r'\ca{v^{*}}=\sqrt[3]{\frac{P_0\,\eta}{2\,k}}=\sqrt[3]{\frac{40\cdot 0.6}{2\cdot 4}}=1.44\,\tfrac{\text{m}}{\text{s}}',
        'g17f': r'\ca{F}=v\,\sqrt{k\,\mu},\qquad \cs{\mu}=\frac{m_R\,m_H}{m_R+m_H}',
        'g18r': r'R_{\text{wall}}=\frac{L}{k\,A},\quad R_{\text{air}}=\frac{1}{h\,A},\quad \cs{h_r}=4\,\varepsilon\,\sigma\,T^3',
        'g18t': r'\ct{\tau}=R\,C',
        'g19p': r'\frac{p_2}{p_1}=\frac{T_2}{T_1}=\frac{288\,\text{K}}{333\,\text{K}}=0.86',
        'g19e': r'\cs{e_s}=6.11\,\text{hPa}\cdot\exp\frac{17.6\,T}{243+T}',
        'g20r': r'\cs{R}=R_z(\text{yaw})\,R_y(\text{pitch})\,R_x(\text{roll})',
        'g20p': r'\ca{p_{\text{parent}}}=t+R\,p_{\text{child}}',
    },
    'A5_part2_eq_',
)
