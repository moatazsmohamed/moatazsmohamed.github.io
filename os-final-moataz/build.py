# -*- coding: utf-8 -*-
import json, html
from data import MCQ, TF, FILL, CORRECT, DEFINE

Q=[]
for i,(q,ar,opts,ans,exp,why) in enumerate(MCQ,1):
    Q.append(dict(sec="mcq",secAr="اختيار من متعدد",n=i,q=q,ar=ar,opts=opts,ans=ans,exp=exp,why=why))
for i,(q,ar,val,exp) in enumerate(TF,1):
    ans=0 if val else 1
    why=["",""]
    why[ans]=exp
    why[1-ans]=("غلط تختار False لأن الجملة صح: "+exp) if val else ("غلط تختار True لأن الجملة غلط: "+exp)
    Q.append(dict(sec="tf",secAr="صح أو غلط",n=i,q=q,ar=ar,opts=["True","False"],ans=ans,exp=exp,why=why))

def gen(sec,secAr,items,mode):
    pool=[it[2] if mode!="correct" else it[3] for it in items]
    for i,it in enumerate(items,1):
        q,ar=it[0],it[1]
        if mode=="correct":
            wrong,correct,exp=it[2],it[3],it[4]
            distract=[wrong]+[pool[(i+3)%len(pool)],pool[(i+7)%len(pool)]]
            # ensure unique and not correct
            seen=[]; 
            for d in distract:
                if d.lower()!=correct.lower() and d not in seen: seen.append(d)
            distract=seen[:3]
        else:
            correct,exp=it[2],it[3]
            distract=[]
            for k in (3,7,11):
                d=pool[(i+k)%len(pool)]
                if d.lower()!=correct.lower() and d not in distract: distract.append(d)
            distract=distract[:3]
        pos=(i*7)%4
        opts=distract[:]; opts.insert(pos,correct)
        why=[]
        for o in opts:
            if o==correct: why.append(exp)
            elif mode=="correct" and o==it[2]: why.append("دي الكلمة الغلط أصلًا في الجملة، والمطلوب تصحيحها إلى «"+correct+"». "+exp)
            else: why.append("«"+o+"» مش هو المطلوب هنا؛ المطلوب «"+correct+"». "+exp)
        Q.append(dict(sec=sec,secAr=secAr,n=i,q=q,ar=ar,opts=opts,ans=pos,exp=exp,why=why))

gen("fill","أكمل",FILL,"fill")
gen("correct","صحّح الكلمة المعلّمة",CORRECT,"correct")
gen("define","اذكر المصطلح",DEFINE,"define")
assert len(Q)==106, len(Q)

data_json=json.dumps(Q,ensure_ascii=False)

sched = r"""
<section id="sched" class="sched hidden">
 <div class="sched-head"><span class="tag">القسم ٢ + ٣</span><h2>مسألة المحاضرات ٧ و٨ و٩ · CPU Scheduling</h2>
 <p>جدول فيه Arrival Time وBurst Time، والمطلوب ترسم Gantt وتحسب ST وCT وTAT وWT وRT والمتوسطات.</p></div>
 <div class="formula">
  <div><b>CT = ST + BT</b><span>في non-preemptive بس. في preemptive: نهاية آخر بلوك في الـ Gantt</span></div>
  <div><b>TAT = CT − AT</b><span>زمن البقاء الكلي في النظام</span></div>
  <div><b>WT = TAT − BT</b><span>= CT − AT − BT</span></div>
  <div><b>RT = ST − AT</b><span>وفي non-preemptive: WT = RT دايمًا</span></div>
 </div>
 <div class="note"><b>الفرق اللي بيلخبط الناس:</b> في <b>non-preemptive</b> بتاخد قرار بس لما الـ CPU يفضى. في <b>preemptive</b> بتاخد قرار عند كل وصول عملية وعند كل انتهاء، وبتقارن الـ <b>remaining time</b> مش الـ BT الأصلي. ولو الـ remaining متساوي: متغيّرش العملية الشغالة، ده بيوفّر context switch.</div>

 <article class="ex"><h3>مثال ١ · FCFS والـ Convoy effect <small>من L7</small></h3>
 <p>P1 (AT 0, BT 24) · P2 (AT 1, BT 3) · P3 (AT 3, BT 3) — الترتيب P1 ← P2 ← P3</p>
 <div class="gantt"><span style="flex:24">P1<small>0–24</small></span><span style="flex:3">P2<small>24–27</small></span><span style="flex:3">P3<small>27–30</small></span></div>
 <div class="tbl"><table><tr><th>Process</th><th>AT</th><th>BT</th><th>ST</th><th>CT</th><th>TAT</th><th>WT</th><th>RT</th></tr>
 <tr><td>P1</td><td>0</td><td>24</td><td>0</td><td>24</td><td>24</td><td>0</td><td>0</td></tr>
 <tr><td>P2</td><td>1</td><td>3</td><td>24</td><td>27</td><td>26</td><td>23</td><td>23</td></tr>
 <tr><td>P3</td><td>3</td><td>3</td><td>27</td><td>30</td><td>27</td><td>24</td><td>24</td></tr>
 <tr class="avg"><td>Average</td><td colspan="4"></td><td>25.67</td><td>15.67</td><td>15.67</td></tr></table></div>
 <p class="why">القصيرين استنوا ورا الطويل: ده الـ Convoy effect، وسببه إن FCFS non-preemptive وبيشتغل بترتيب الوصول.</p></article>

 <article class="ex"><h3>مثال ٢ · SJF غير preemptive <small>مسألة «Your turn» بتاعة L8</small></h3>
 <p>P1 (0, 6) · P2 (1, 8) · P3 (2, 7) · P4 (3, 3)</p>
 <p><b>t=0:</b> P1 لوحده فيشتغل 0–6. <b>t=6:</b> الموجودين P2(8) وP3(7) وP4(3) فالأقصر P4 يشتغل 6–9. <b>t=9:</b> الأقصر P3(7) يشتغل 9–16. <b>t=16:</b> P2 يشتغل 16–24.</p>
 <div class="gantt"><span style="flex:6">P1<small>0–6</small></span><span style="flex:3">P4<small>6–9</small></span><span style="flex:7">P3<small>9–16</small></span><span style="flex:8">P2<small>16–24</small></span></div>
 <div class="tbl"><table><tr><th>Process</th><th>AT</th><th>BT</th><th>ST</th><th>CT</th><th>TAT</th><th>WT</th><th>RT</th></tr>
 <tr><td>P1</td><td>0</td><td>6</td><td>0</td><td>6</td><td>6</td><td>0</td><td>0</td></tr>
 <tr><td>P2</td><td>1</td><td>8</td><td>16</td><td>24</td><td>23</td><td>15</td><td>15</td></tr>
 <tr><td>P3</td><td>2</td><td>7</td><td>9</td><td>16</td><td>14</td><td>7</td><td>7</td></tr>
 <tr><td>P4</td><td>3</td><td>3</td><td>6</td><td>9</td><td>6</td><td>3</td><td>3</td></tr>
 <tr class="avg"><td>Average</td><td colspan="4"></td><td>12.25</td><td>6.25</td><td>6.25</td></tr></table></div></article>

 <article class="ex"><h3>مثال ٣ · SRTF <small>مسألة «Your turn» بتاعة L9</small></h3>
 <p>P1 (0, 8) · P2 (1, 4) · P3 (2, 9) · P4 (3, 5)</p>
 <p><b>t=0:</b> P1. <b>t=1:</b> P2(4) أصغر من remaining بتاع P1(7) فيقطعه. <b>t=2:</b> P3(9) أكبر فمفيش تبديل. <b>t=3:</b> P4(5) أكبر من remaining بتاع P2(2) فمفيش تبديل. <b>t=5:</b> P2 خلّص، الأصغر P4(5) قبل P1(7) وP3(9). <b>t=10:</b> P1(7) قبل P3(9). <b>t=17:</b> P3 لحد 26.</p>
 <div class="gantt"><span style="flex:1">P1<small>0–1</small></span><span style="flex:4">P2<small>1–5</small></span><span style="flex:5">P4<small>5–10</small></span><span style="flex:7">P1<small>10–17</small></span><span style="flex:9">P3<small>17–26</small></span></div>
 <div class="tbl"><table><tr><th>Process</th><th>AT</th><th>BT</th><th>ST</th><th>CT</th><th>TAT</th><th>WT</th><th>RT</th></tr>
 <tr><td>P1</td><td>0</td><td>8</td><td>0</td><td>17</td><td>17</td><td>9</td><td>0</td></tr>
 <tr><td>P2</td><td>1</td><td>4</td><td>1</td><td>5</td><td>4</td><td>0</td><td>0</td></tr>
 <tr><td>P3</td><td>2</td><td>9</td><td>17</td><td>26</td><td>24</td><td>15</td><td>15</td></tr>
 <tr><td>P4</td><td>3</td><td>5</td><td>5</td><td>10</td><td>7</td><td>2</td><td>2</td></tr>
 <tr class="avg"><td>Average</td><td colspan="4"></td><td>13.00</td><td>6.50</td><td>4.25</td></tr></table></div>
 <p class="why">ST هي أول مرة العملية تاخد الـ CPU، وCT نهاية آخر بلوك ليها. عشان كده WT وRT اختلفوا عند P1.</p></article>

 <article class="ex"><h3>مثال ٤ · تمرين بحلّه بتلات طرق</h3>
 <p>P1 (0, 5) · P2 (1, 3) · P3 (2, 1) · P4 (4, 2)</p>
 <h4>FCFS</h4><div class="gantt"><span style="flex:5">P1<small>0–5</small></span><span style="flex:3">P2<small>5–8</small></span><span style="flex:1">P3<small>8–9</small></span><span style="flex:2">P4<small>9–11</small></span></div>
 <p class="avgline">Average TAT = 6.50 · WT = 3.75 · RT = 3.75</p>
 <h4>SJF غير preemptive</h4><div class="gantt"><span style="flex:5">P1<small>0–5</small></span><span style="flex:1">P3<small>5–6</small></span><span style="flex:2">P4<small>6–8</small></span><span style="flex:3">P2<small>8–11</small></span></div>
 <p class="avgline">Average TAT = 5.75 · WT = 3.00 · RT = 3.00</p>
 <h4>SRTF</h4><div class="gantt"><span style="flex:1">P1<small>0–1</small></span><span style="flex:1">P2<small>1–2</small></span><span style="flex:1">P3<small>2–3</small></span><span style="flex:2">P2<small>3–5</small></span><span style="flex:2">P4<small>5–7</small></span><span style="flex:4">P1<small>7–11</small></span></div>
 <div class="tbl"><table><tr><th>Process</th><th>AT</th><th>BT</th><th>ST</th><th>CT</th><th>TAT</th><th>WT</th><th>RT</th></tr>
 <tr><td>P1</td><td>0</td><td>5</td><td>0</td><td>11</td><td>11</td><td>6</td><td>0</td></tr>
 <tr><td>P2</td><td>1</td><td>3</td><td>1</td><td>5</td><td>4</td><td>1</td><td>0</td></tr>
 <tr><td>P3</td><td>2</td><td>1</td><td>2</td><td>3</td><td>1</td><td>0</td><td>0</td></tr>
 <tr><td>P4</td><td>4</td><td>2</td><td>5</td><td>7</td><td>3</td><td>1</td><td>1</td></tr>
 <tr class="avg"><td>Average</td><td colspan="4"></td><td>4.75</td><td>2.00</td><td>0.25</td></tr></table></div>
 <p class="why">المقارنة: FCFS WT ‏3.75 ← SJF ‏3.00 ← SRTF ‏2.00. كل ما تقرّب من الأقصر، الانتظار يقل، بس الـ context switches تزيد.</p></article>

 <div class="sched-head"><span class="tag">القسم ٣</span><h2>خلاصة الإنقاذ · ٢٠ نقطة</h2><p>لو مش فاضل غير ساعة، اقرا الصفحة دي بس.</p></div>
 <ol class="summary">
  <li>الـ OS وسيط بين المستخدم والهاردوير + <b>resource allocator</b> + <b>control program</b>.</li>
  <li><b>mode bit:</b> User = 1، Kernel = 0. والـ system call هي البوابة للـ OS.</li>
  <li>الـ <b>bootstrap</b> في ROM وبيحمّل الـ kernel وقت الـ booting.</li>
  <li><b>Interrupt</b> = إشارة هاردوير. <b>Trap/Exception</b> = من السوفتوير (خطأ أو طلب مستخدم).</li>
  <li><b>Interrupt vector</b> = عناوين الـ ISRs.</li>
  <li>الهرم: <b>Registers &gt; Cache &gt; RAM &gt; SSD/HDD &gt; Tape</b>. الأصغر هو الأسرع والأغلى.</li>
  <li>الـ RAM <b>volatile</b>، والـ ROM والـ SSD <b>nonvolatile</b>.</li>
  <li>الـ CPU بيوصل للـ RAM مباشرة بس. <b>DMA</b> للبلوكات الكبيرة من غير تدخل CPU، interrupt واحد في الآخر.</li>
  <li><b>Device-status table</b> = نوع وعنوان وحالة كل جهاز.</li>
  <li><b>AMP</b> = master/slaves، <b>SMP</b> = peers متساويين، <b>Cluster</b> = أجهزة مستقلة + SAN.</li>
  <li>Program ساكن (passive)، Process نشط (active). الحالات: New ← Ready ← Running ← Waiting ← Terminated.</li>
  <li><b>Ready</b> = مستنية CPU. <b>Waiting</b> = مستنية I/O.</li>
  <li><b>Multiprogramming</b> = أكتر من job في الذاكرة.</li>
  <li><b>Timesharing</b> = تقسيم الوقت للتفاعل.</li>
  <li><b>Long-term</b> يدخّل، <b>Short-term</b> يختار من ready queue، <b>Medium-term (swapper)</b> يطلّع ويرجّع من الذاكرة.</li>
  <li><b>Scheduler</b> يختار / <b>Dispatcher</b> ينفّذ (context switch). Dispatch latency لازم تكون صغيرة.</li>
  <li>المقاييس: throughput وutilization <b>تزيد</b>؛ waiting وturnaround وresponse <b>تقل</b>.</li>
  <li><b>CT = ST + BT</b> (non-preemptive) / نهاية آخر بلوك (preemptive). <b>TAT = CT − AT</b>. <b>WT = CT − AT − BT</b>. <b>RT = ST − AT</b>.</li>
  <li><b>FCFS</b> = FIFO + convoy effect. <b>SJF</b> أقل WT بس محتاج BT وممكن starvation. <b>SRTF</b> preemptive وcontext switches أكتر.</li>
  <li>في preemptive: قرار عند كل وصول وكل انتهاء، قارن الـ remaining، والتساوي = متغيّرش. <b>Deadlock:</b> Prevention (تصميم) / Avoidance (Banker's) / Detection (يسمح ثم يكتشف) / Ignorance. الشرط المميز: <b>circular wait</b>.</li>
 </ol>
</section>
"""

template = open('template.txt',encoding='utf-8').read()
out = template.replace('__DATA__', data_json).replace('__SCHED__', sched)
open('index.txt','w',encoding='utf-8').write(out)
print('questions',len(Q),'bytes',len(out.encode()))
