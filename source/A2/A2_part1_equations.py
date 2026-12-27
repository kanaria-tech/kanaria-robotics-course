import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

b = lambda s: r'\begin{bmatrix}' + s + r'\end{bmatrix}'
render(
    {
        # A2_part1_eq_rot: A2, part 1, slide 10, topic A2.1
        'rot': r'{}^{A}\!R_{B}=' + b(r'\cx{\cos\theta} & \cy{-\sin\theta}\\ \cx{\sin\theta} & \cy{\cos\theta}'),
        # A2_part1_eq_rotnum: A2, part 1, slide 10, topic A2.1
        'rotnum': b(r'\cx{0.866}&\cy{-0.500}\\ \cx{0.500}&\cy{0.866}') + b(r'2\\1') + '=' + b(r'1.232\\1.866'),
        # A2_part1_eq_rotcols: A2, part 1, slide 10, topic A2.1
        'rotcols': b(r'1.23\\1.87') + r'=2\,' + b(r'\cx{0.87}\\\cx{0.50}') + r'+1\,' + b(r'\cy{-0.50}\\\cy{0.87}'),
        # A2_part1_eq_inv: A2, part 1, slide 11, topic A2.1
        'inv': r'R^{-1}=R^{\mathsf T}',
        # A2_part1_eq_len: A2, part 1, slide 11, topic A2.1
        'len': r'\lVert R\,v\rVert=\lVert v\rVert',
        # A2_part1_eq_det: A2, part 1, slide 11, topic A2.1
        'det': r'\det R=+1',
        # A2_part1_eq_hom: A2, part 1, slide 13, topic A2.1
        'hom': b(r'p_A\\1') + '=' + b(r'\ct{{}^{A}\!R_{B}} & \ca{{}^{A}t_{B}}\\ 0\;\;0\;\;0 & 1') + b(r'p_B\\1'),
        # A2_part1_eq_homnum: A2, part 1, slide 13, topic A2.1
        'homnum': b(r'0.62\\0.05\\0.06\\1')
        + '='
        + b(r'\ct{0}&\ct{-1}&\ct{0}&\ca{0.50}\\ \ct{-1}&\ct{0}&\ct{0}&\ca{0.10}\\ \ct{0}&\ct{0}&\ct{-1}&\ca{0.80}\\0&0&0&1')
        + b(r'\cs{0.05}\\\cs{-0.12}\\\cs{0.74}\\1'),
        # A2_part1_eq_chain: A2, part 1, slide 14, topic A2.1
        'chain': r'\T{\text{base}}{\text{cup}}=\T{\text{base}}{\ca{\text{cam}}}\;\T{\ca{\text{cam}}}{\text{cup}}',
        # A2_part1_eq_chaininv: A2, part 1, slide 14, topic A2.1
        'chaininv': r'\T{\text{hand}}{\text{cup}}=\bigl(\T{\text{base}}{\text{hand}}\bigr)^{-1}\;\T{\text{base}}{\ca{\text{cam}}}\;\T{\ca{\text{cam}}}{\text{cup}}',
        # A2_part1_eq_Tinv: A2, part 1, slide 14, topic A2.1
        'Tinv': r'T^{-1}=' + b(r'\ct{R^{\mathsf T}} & \ca{-R^{\mathsf T}t}\\ 0\;\;0\;\;0 & 1'),
        # A2_part1_eq_rpy: A2, part 1, slide 21, topic A2.7
        'rpy': r'R=\cz{R_z(\text{yaw})}\;\cy{R_y(\text{pitch})}\;\cx{R_x(\text{roll})}',
        # A2_part1_eq_rpy2: A2, part 1, slide 21, topic A2.7
        'rpy2': r'R=\cx{R_x(\alpha)}\;\cy{R_y(\beta)}\;\cz{R_z(\gamma)}',
        # A2_part1_eq_quat: A2, part 1, slide 23, topic A2.7
        'quat': r'q=\bigl(\,\ca{\cos\tfrac{\theta}{2}},\;\ct{n_x}\sin\tfrac{\theta}{2},\;\ct{n_y}\sin\tfrac{\theta}{2},\;\ct{n_z}\sin\tfrac{\theta}{2}\bigr)',
        # A2_part1_eq_fkx: A2, part 1, slide 27, topic A2.2
        'fkx': r'x=l_1\cos \ct{q_1}+\cs{l_2}\cos(\ct{q_1}+\ca{q_2})',
        # A2_part1_eq_fky: A2, part 1, slide 27, topic A2.2
        'fky': r'y=l_1\sin \ct{q_1}+\cs{l_2}\sin(\ct{q_1}+\ca{q_2})',
        # A2_part1_eq_fkT: A2, part 1, slide 29, topic A2.2
        'fkT': r'\T{\text{base}}{\text{hand}}=R(\ct{q_1})\;X(l_1)\;R(\ca{q_2})\;X(\cs{l_2})',
        # A2_part1_eq_ik1: A2, part 1, slide 34, topic A2.3
        'ik1': r'd^2=x^2+y^2',
        # A2_part1_eq_ik2: A2, part 1, slide 34, topic A2.3
        'ik2': r'\cos \ca{q_2}=\frac{d^2-l_1^2-l_2^2}{2\,l_1 l_2}',
        # A2_part1_eq_ik3: A2, part 1, slide 34, topic A2.3
        'ik3': r'\ct{q_1}=\operatorname{atan2}(y,x)-\operatorname{atan2}\bigl(l_2\sin \ca{q_2},\;l_1+l_2\cos \ca{q_2}\bigr)',
        # A2_part1_eq_iknum: A2, part 1, slide 36, topic A2.3
        'iknum': r'q\;\leftarrow\;q+J^{+}(q)\,\bigl(x_{\text{target}}-f(q)\bigr)',
        # A2_part1_eq_jdef: A2, part 1, slide 41, topic A2.8
        'jdef': r'\dot x=J(q)\,\dot q',
        # A2_part1_eq_jform: A2, part 1, slide 42, topic A2.8
        'jform': r'J='
        + b(r'\ct{-l_1\sin q_1-l_2\sin(q_1{+}q_2)} & \ca{-l_2\sin(q_1{+}q_2)}\\ \ct{\;\;\,l_1\cos q_1+l_2\cos(q_1{+}q_2)} & \ca{\;\;\,l_2\cos(q_1{+}q_2)}'),
        # A2_part1_eq_jnum: A2, part 1, slide 42, topic A2.8
        'jnum': r'J=' + b(r'\ct{-0.490}&\ca{-0.290}\\ \ct{0.424}&\ca{0.078}') + r'\qquad\det J=l_1l_2\sin \ca{q_2}=0.085',
        # A2_part1_eq_jsolve: A2, part 1, slide 42, topic A2.8
        'jsolve': r'\dot q=J^{-1}' + b(r'0\\-0.10') + '=' + b(r'\ct{-0.34}\\\ca{0.58}') + r'\tfrac{\text{rad}}{\text{s}}',
        # A2_part1_eq_dls: A2, part 1, slide 46, topic A2.8
        'dls': r'\dot q=J^{\mathsf T}\bigl(JJ^{\mathsf T}+\ca{\lambda^2}I\bigr)^{-1}\,v',
        # A2_part1_eq_tau: A2, part 1, slide 47, topic A2.8
        'tau': r'\tau=J^{\mathsf T}F',
        # A2_part1_eq_jt: not on a slide
        'jt': r'\Delta q=\alpha\,J^{\mathsf T}e',
        # A2_part1_eq_null: A2, part 1, slide 37, topic A2.3
        'null': r'\dot q=J^{+}v+\ct{(I-J^{+}J)\,z}',
        # ---- equations of the reworked deck (main part)
        'camwalk': b(r'0.62\\0.05\\0.06') + '=' + b(r'\ca{0.50}\\\ca{0.10}\\\ca{0.80}') + '+' + b(r'\cs{0.12}\\\cs{-0.05}\\\cs{-0.74}'),
        'posenum': b(r'0.62\\0.05\\0.06') + '=' + b(r'\ct{0}&\ct{-1}&\ct{0}\\ \ct{-1}&\ct{0}&\ct{0}\\ \ct{0}&\ct{0}&\ct{-1}') + b(r'\cs{0.05}\\\cs{-0.12}\\\cs{0.74}') + '+' + b(r'\ca{0.50}\\\ca{0.10}\\\ca{0.80}'),
        'chain6': r'\T{\text{base}}{\text{hand}}=T_1(\ct{q_1})\;T_2(\ct{q_2})\;T_3(\ct{q_3})\;T_4(\ct{q_4})\;T_5(\ct{q_5})\;T_6(\ct{q_6})',
        'fk2': b(r'x\\y') + r'=l_1' + b(r'\cos \ct{q_1}\\ \sin \ct{q_1}') + r'+\cs{l_2}' + b(r'\cos(\ct{q_1}+\ca{q_2})\\ \sin(\ct{q_1}+\ca{q_2})'),
        'chain2': r'\T{\text{shoulder}}{\text{hand}}=\underbrace{\text{turn}(\ct{q_1})\;\text{walk}(0.40)}_{T_1(\ct{q_1})}\;\;\underbrace{\text{turn}(\ca{q_2})\;\text{walk}(\cs{0.30})}_{T_2(\ca{q_2})}',
        'cosrule': r'\cos \ca{q_2}=\frac{d^2-l_1^2-l_2^2}{2\,l_1\,l_2}=\frac{0.41988-0.160-0.090}{2\cdot 0.40\cdot 0.30}=0.708',
        'jspeed': b(r'\text{right}\\\text{up}') + '=' + b(r'\ct{-0.49}&\ca{-0.29}\\ \ct{0.42}&\ca{0.08}') + b(r'\ct{\text{shoulder}}\\\ca{\text{elbow}}'),
        # ---- Go deeper
        'swapcam': r'{}^{\text{body}}\!R_{\text{camera}}=' + b(r'0&0&1\\-1&0&0\\0&-1&0'),
        'swapunity': r'p_{\text{ROS}}=C\,p_{\text{Unity}},\quad C=' + b(r'0&0&1\\-1&0&0\\0&1&0') + r',\quad \det C=\ca{-1}',
        'swaprot': r"R'=C\,R\,C^{\mathsf T}",
        'so3': r'SO(3)=\{\,R\in\mathbb R^{3\times 3}:\;R^{\mathsf T}R=I,\;\det R=+1\,\}',
        'repair': r"R'=U\,\operatorname{diag}\bigl(1,\,1,\,\det(UV^{\mathsf T})\bigr)\,V^{\mathsf T}\qquad\text{with}\quad R=U\,\Sigma\,V^{\mathsf T}",
        'rodrigues': r'R=\exp\bigl(\ca{\theta}\,[\ct{n}]_\times\bigr)=I+\sin\ca{\theta}\,[\ct{n}]_\times+(1-\cos\ca{\theta})\,[\ct{n}]_\times^2',
        'hat': r'[\ct{n}]_\times=' + b(r'0&-\ct{n_z}&\ct{n_y}\\ \ct{n_z}&0&-\ct{n_x}\\ -\ct{n_y}&\ct{n_x}&0'),
        'logangle': r'\ca{\theta}=\arccos\frac{\operatorname{tr}(R_1^{\mathsf T}R_2)-1}{2}',
        'logaxis': r'\ct{n}=\frac{1}{2\sin\ca{\theta}}' + b(r'R_{32}-R_{23}\\R_{13}-R_{31}\\R_{21}-R_{12}'),
        'dhrow': r'T_i=R_z(\ct{q_i})\;\mathrm{Trans}_z(d_i)\;\mathrm{Trans}_x(a_i)\;R_x(\alpha_i)',
        'poe': r'T(q)=e^{[\mathcal S_1]\ct{q_1}}\;e^{[\mathcal S_2]\ct{q_2}}\cdots e^{[\mathcal S_6]\ct{q_6}}\;M',
        'screw': r'\mathcal S_i=' + b(r'\ct{a_i}\\ -\ct{a_i}\times o_i'),
        'calib': r'\text{measured}-\text{computed}\;\approx\;J_p\,\ca{\Delta p}',
        'erate': r'\omega=' + b(r'\cos\theta\cos\psi&-\sin\psi&0\\ \cos\theta\sin\psi&\cos\psi&0\\ -\sin\theta&0&1') + b(r'\cx{\dot\varphi}\\\cy{\dot\theta}\\\cz{\dot\psi}') + r',\quad \det=\ca{\cos\theta}',
        'qprod': r"(\ca{w},\ct{v})(\ca{w'},\ct{v'})=\bigl(\ca{w}\ca{w'}-\ct{v}\cdot \ct{v'},\;\;\ca{w}\ct{v'}+\ca{w'}\ct{v}+\ct{v}\times \ct{v'}\bigr)",
        'qrot': r"(0,p')=q\,(0,p)\,q^{*},\qquad q^{*}=(\ca{w},-\ct{v})",
        'slerp': r'q(s)=\frac{\sin\bigl((1-s)\Omega\bigr)}{\sin\Omega}\,q_0+\frac{\sin(s\,\Omega)}{\sin\Omega}\,q_1,\qquad \cos\Omega=q_0\cdot q_1',
        'sixd': r'\cx{r_1}=\frac{a}{\lVert a\rVert},\quad \cy{r_2}=\frac{b-(\cx{r_1}\cdot b)\,\cx{r_1}}{\lVert b-(\cx{r_1}\cdot b)\,\cx{r_1}\rVert},\quad \cz{r_3}=\cx{r_1}\times \cy{r_2}',
        'jcol': r'J_i=' + b(r'\ct{a_i}\\ \ct{a_i}\times(p-o_i)'),
        'twist': r'\mathcal V=' + b(r'\omega\\v') + r',\qquad \mathcal V_A=\mathrm{Ad}_T\,\mathcal V_B,\qquad \mathrm{Ad}_T=' + b(r'R&0\\ [t]_\times R&R'),
        'wrench': r'\mathcal F=' + b(r'm\\f') + r',\qquad \mathcal F_B=\mathrm{Ad}_T^{\mathsf T}\,\mathcal F_A,\qquad \tau=J_A^{\mathsf T}\mathcal F_A=J_B^{\mathsf T}\mathcal F_B',
        'work': r'\tau^{\mathsf T}\,\delta q=F^{\mathsf T}\,\delta x=F^{\mathsf T}J\,\delta q\quad\Rightarrow\quad \tau=J^{\mathsf T}F',
        'axxb': r'A=H_j^{-1}H_i,\qquad B=C_j\,C_i^{-1},\qquad A\,\ca{X}=\ca{X}\,B',
        'qhalf': r"p'=\Bigl(\cos^2\tfrac{\theta}{2}-\sin^2\tfrac{\theta}{2}\Bigr)\,p+2\sin\tfrac{\theta}{2}\cos\tfrac{\theta}{2}\;(\ct{n}\times p)=\cos\theta\;p+\sin\theta\;(\ct{n}\times p)",
        'twists': r'\mathcal V_s=' + b(r'\omega\\ \dot p-\omega\times p') + r'=\mathrm{Ad}_T\,\mathcal V_b,\qquad \mathcal V_b=' + b(r'R^{\mathsf T}\omega\\ R^{\mathsf T}\dot p'),
        'svd': r'J=U\,\Sigma\,V^{\mathsf T},\qquad w=\sqrt{\det(JJ^{\mathsf T})}=\sigma_1\sigma_2\cdots\sigma_m',
        'dlsgain': r'\frac{1}{\sigma}\;\longrightarrow\;\frac{\sigma}{\sigma^2+\ca{\lambda^2}}',
    },
    'A2_part1_eq_',
)
