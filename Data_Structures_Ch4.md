CH4
```python
import json

single_questions = [
  # Unit 1: Pointers & Dynamic Memory (5: 2E, 2M, 1H)
  {
    "q": 1, "score": 1, "ans": "B",
    "text": "在 C 語言中，關於指標 (Pointers) 相關運算子的定義與用途，下列敘述何者正確？（單選題）",
    "opts": [
      "<code>*</code> 是取址運算子 (address operator)，用於取得變數在記憶體中的位址。",
      "<code>&amp;</code> 是取址運算子 (address operator)，用於回傳變數的記憶體位址；<code>*</code> 則是反參考運算子 (dereferencing operator)。",
      "若宣告 <code>int i, *pi;</code>，執行 <code>*pi = &amp;i;</code> 可將變數 <code>i</code> 的位址指派給指標 <code>pi</code>。",
      "若指標 <code>pi</code> 指向變數 <code>i</code>，執行 <code>pi = 10;</code> 可將整數 10 存入變數 <code>i</code> 的記憶體空間中。"
    ],
    "exp": "在 C 語言中，& 為取址運算子（如 pi = &i），* 為反參考（間接）運算子（如 *pi = 10）。選項 A 與 C 將 & 與 * 的用途對調；選項 D 直接修改指標本身的位址值而非所指變數的值。"
  },
  {
    "q": 2, "score": 1, "ans": "C",
    "text": "關於動態記憶體配置函數 <code>malloc</code> 與 <code>free</code> 的特性，下列敘述何者正確？（單選題）",
    "opts": [
      "<code>malloc</code> 會在編譯時期 (compile-time) 於堆疊區 (stack) 預先保留固定大小的記憶體空間。",
      "使用 <code>malloc</code> 配置記憶體並使用完畢後，系統會自動回收該區塊，不需呼叫 <code>free</code>。",
      "<code>malloc</code> 在執行時期 (run-time) 於堆積區 (heap) 配置所需大小的記憶體，當系統無足夠可用記憶體時會回傳 <code>NULL</code>。",
      "呼叫 <code>free(ptr)</code> 後，指標變數 <code>ptr</code> 本身會自動被設為 <code>NULL</code>，不需手動處理。"
    ],
    "exp": "malloc 於執行時期從 heap 配置記憶體，若記憶體不足則回傳 NULL；不再需要時須呼叫 free 歸還系統。free(ptr) 僅釋放 ptr 所指區塊，不會自動將 ptr 設為 NULL。"
  },
  {
    "q": 3, "score": 1, "ans": "D",
    "text": "假設在 C 語言中有以下程式片段，且 <code>malloc</code> 皆配置成功：<pre>int i = 5, *pi;\nfloat *pf;\npi = (int *) malloc(sizeof(int));\n*pi = 1024;\npf = (float *) pi;</pre>關於此程式片段的執行與型別轉換，下列敘述何者正確？（單選題）",
    "opts": [
      "<code>pi</code> 與 <code>i</code> 在記憶體中指向完全相同的位址。",
      "<code>pf = (float *) pi;</code> 會在堆積區額外配置一塊 <code>sizeof(float)</code> 的新空間並複製數值 1024。",
      "在 C 語言中不同型別指標之間的轉換不需使用明確型別轉型 (explicit type cast)，編譯器會自動轉換內部二進位格式。",
      "指標變數 <code>pi</code> 與 <code>pf</code> 儲存相同的記憶體位址，且為了安全性與可讀性，指標型別轉換時應使用明確型別轉型。"
    ],
    "exp": "pi 指向 malloc 配置的新 heap 空間（與 i 的位址不同）；(float *)pi 僅進行指標型別轉型，pf 與 pi 指向同一位址，並未重新配置空間。良好習慣為指標未指向物件時設為 NULL，且跨型別指標轉換使用明確型別轉型。"
  },
  {
    "q": 4, "score": 1, "ans": "A",
    "text": "關於巨集 <code>#define IS_FULL(ptr) (!(ptr))</code> 與 <code>#define IS_EMPTY(ptr) (!(ptr))</code> 在鏈結串列實作中的判斷邏輯，下列敘述何者正確？（單選題）",
    "opts": [
      "當呼叫 <code>malloc</code> 配置新節點回傳 <code>NULL</code> 時，<code>IS_FULL(ptr)</code> 會評估為真（非 0），代表記憶體已滿。",
      "當指標 <code>ptr</code> 指向串列的第一個節點（非 <code>NULL</code>）時，<code>IS_EMPTY(ptr)</code> 會評估為真。",
      "<code>IS_FULL(ptr)</code> 只有在 <code>ptr</code> 指向的節點其 <code>link</code> 欄位為 <code>NULL</code> 時才會成立。",
      "在鏈結串列中，<code>IS_FULL(ptr)</code> 用於檢查串列節點數量是否已達到預先宣告的陣列上限 <code>MAX_SIZE</code>。"
    ],
    "exp": "在 C 語言中，NULL 邏輯值為 0，故 !(ptr) 在 ptr == NULL 時為 1（真）。剛呼叫 malloc 後若 ptr 為 NULL，表示無可用記憶體（IS_FULL 為真）；若串列頭指標 ptr 為 NULL，表示串列為空（IS_EMPTY 為真）。"
  },
  {
    "q": 5, "score": 1, "ans": "B",
    "text": "在部分系統環境中，指標的位元組大小與 <code>int</code> 型別相同。若程式設計師在定義一個「應該回傳指標」的 C 函數時，不小心省略了函數的回傳型別宣告，可能會導致什麼潛在風險？（單選題）",
    "opts": [
      "函數的回傳型別會預設為 <code>void</code>，導致無法在函數內部使用 <code>return</code> 敘述。",
      "函數的回傳型別會預設為 <code>int</code>，後續若直接當作指標使用，可能因型別混淆而引發錯誤。",
      "編譯器會自動將該函數的回傳型別推導為 <code>void *</code>，因此不會產生任何型別問題。",
      "系統會自動在函數結束時呼叫 <code>free()</code> 釋放函數內配置的動態記憶體。"
    ],
    "exp": "在傳統 C 語言中，省略函數回傳型別時預設為 int；由於許多系統上指標與 int 大小相同，該 int 回傳值後續可能被誤解為指標位址，造成危險。"
  },

  # Unit 2: Singly Linked Lists & Chain (9: 3E, 3M, 3H)
  {
    "q": 6, "score": 1, "ans": "C",
    "text": "相較於使用一維陣列儲存有序串列 (ordered list)，採用「鏈結表示法 (linked representation)」的主要優點為何？（單選題）",
    "opts": [
      "所有節點必須儲存在連續的記憶體位置，因此可透過索引在 O(1) 時間內隨機存取第 k 個元素。",
      "每個節點不需額外儲存指標欄位，因此總記憶體使用量必定少於陣列表示法。",
      "元素可分散存放在記憶體任意位置，進行任意插入與刪除時不需大量搬移既有元素。",
      "在單向鏈結串列中，給定任一節點指標 <code>ptr</code>，皆可在 O(1) 時間內直接存取其前驅節點 (predecessor)。"
    ],
    "exp": "鏈結串列節點不需連續存放，插入與刪除只需修改指標連結，免去陣列搬移資料的 O(n) 成本與預留空間浪費；缺點是需額外空間存 link，且單向串列無法由 ptr 直接往回找前驅節點。"
  },
  {
    "q": 7, "score": 1, "ans": "A",
    "text": "在 C 語言中定義單向鏈結串列的節點結構時，使用自我參考結構 (Self-Referential Structures) 的主要目的為何？（單選題）",
    "opts": [
      "讓結構內部包含一個或多個指向相同結構型別的指標成員，藉此將各個節點串接起來。",
      "讓結構在宣告變數時自動呼叫 <code>malloc</code> 配置下一個節點的記憶體空間。",
      "讓結構在記憶體中自動形成一個大小固定的連續陣列。",
      "讓結構內部的資料欄位與指標欄位共用同一塊記憶體空間以節省記憶體。"
    ],
    "exp": "自我參考結構（如 struct list { char data; struct list *link; };）在成員中包含指向自身結構型別的指標，使節點得以動態串接。"
  },
  {
    "q": 8, "score": 1, "ans": "D",
    "text": "若 <code>ptr</code> 為指向一個非空單向鏈結串列第一個節點的指標（節點成員為 <code>data</code> 與 <code>link</code>），則下列哪一個運算式等同於 <code>ptr→data</code>？（單選題）",
    "opts": [
      "<code>*ptr.data</code>",
      "<code>&amp;ptr.data</code>",
      "<code>(*ptr)→data</code>",
      "<code>(*ptr).data</code>"
    ],
    "exp": "箭頭運算子 ptr→data 是 (*ptr).data 的簡寫。因 . 的優先權高於 *，若寫成 *ptr.data 會被解讀為 *(ptr.data) 而產生編譯錯誤。"
  },
  {
    "q": 9, "score": 1, "ans": "B",
    "text": "假設有一個非空單向鏈結串列 <code>*ptr</code>，欲將一個已配置好資料的新節點 <code>temp</code> 插入到串列中已知節點 <code>node</code> 之後，下列哪一組指標賦值順序是正確的？（單選題）",
    "opts": [
      "<code>node→link = temp; temp→link = node→link;</code>",
      "<code>temp→link = node→link; node→link = temp;</code>",
      "<code>temp→link = node; node→link = temp→link;</code>",
      "<code>node→link = temp→link; temp→link = node;</code>"
    ],
    "exp": "必須先將 temp→link 指向原本 node→link 所指的後續節點，再將 node→link 改指向 temp。若先執行 node→link = temp，原本 node 之後的串列位址就會遺失，導致 temp→link 指向自己。"
  },
  {
    "q": 10, "score": 1, "ans": "C",
    "text": "考慮單向鏈結串列的刪除函數 <code>void delete(list_pointer *ptr, list_pointer trail, list_pointer node)</code>，其中 <code>*ptr</code> 指向串列開頭，<code>node</code> 為欲刪除的節點，<code>trail</code> 為 <code>node</code> 的前一個節點。當 <code>trail == NULL</code> 時，代表何種情況且應如何更新指標？（單選題）",
    "opts": [
      "代表 <code>node</code> 是串列的最後一個節點，應執行 <code>*ptr = NULL;</code>。",
      "代表串列為空，不需修改任何指標即可直接 <code>free(node);</code>。",
      "代表 <code>node</code> 是串列的第一個節點，應執行 <code>*ptr = (*ptr)→link;</code> 後再釋放 <code>node</code>。",
      "代表 <code>node</code> 不存在於串列中，應直接結束函數。"
    ],
    "exp": "當 trail == NULL 時，表示被刪除的 node 沒有前驅節點，即為首節點（*ptr == node），因此需將頭指標 *ptr 移往 (*ptr)→link，再 free(node)。"
  },
  {
    "q": 11, "score": 1, "ans": "A",
    "text": "關於「鏈 (Chain)」的定義與走訪函數 <code>print_list(list_pointer ptr)</code>，下列敘述何者正確？（單選題）",
    "opts": [
      "Chain 是指最後一個節點之 <code>link</code> 欄位為 <code>NULL</code> 的單向鏈結串列，走訪長度為 n 的 chain 時間複雜度為 O(n)。",
      "Chain 是指最後一個節點之 <code>link</code> 欄位指向第一個節點的單向鏈結串列。",
      "在 <code>print_list(list_pointer ptr)</code> 中執行 <code>for (; ptr; ptr = ptr→link)</code> 後，呼叫端的頭指標變數也會變成 <code>NULL</code>。",
      "若 chain 為空（<code>ptr == NULL</code>），執行 <code>print_list</code> 會發生無限迴圈。"
    ],
    "exp": "教材定義 Chain 為最後一個節點具有 NULL link 的單向鏈結串列；走訪需經過全部 n 個節點，時間為 O(n)。C 語言參數為傳值（call by value），修改函數內的局部指標 ptr 不影響呼叫端的原指標。"
  },
  {
    "q": 12, "score": 1, "ans": "D",
    "text": "追蹤以下反轉單向鏈結串列 (Invert Singly Linked List) 的 C 函數：<pre>list_pointer invert(list_pointer lead) {\n  list_pointer middle, trail;\n  middle = NULL;\n  while (lead) {\n    trail = middle;\n    middle = lead;\n    lead = lead→link;\n    middle→link = trail;\n  }\n  return middle;\n}</pre>若輸入串列為 <code>10 → 20 → 30 → NULL</code>，當 <code>while</code> 迴圈執行完第 2 次疊代（剛完成 <code>middle→link = trail;</code>）時，各指標的狀態為何？（單選題）",
    "opts": [
      "<code>lead</code> 指向 20，<code>middle</code> 指向 10，<code>trail</code> 為 <code>NULL</code>。",
      "<code>lead</code> 指向 30，<code>middle</code> 指向 20，<code>trail</code> 指向 30。",
      "<code>lead</code> 為 <code>NULL</code>，<code>middle</code> 指向 30，<code>trail</code> 指向 20。",
      "<code>lead</code> 指向 30，<code>middle</code> 指向 20，<code>trail</code> 指向 10，且節點 20 的 <code>link</code> 指向節點 10。"
    ],
    "exp": "第 1 次疊代後：trail=NULL, middle=10, lead=20, 10→link=NULL。第 2 次疊代後：trail=10, middle=20, lead=30, 20→link=10。完整執行時間複雜度為 O(length)。"
  },
  {
    "q": 13, "score": 1, "ans": "B",
    "text": "考慮串接兩個單向鏈結串列的函數 <code>list_pointer concatenate(list_pointer ptr1, list_pointer ptr2)</code>，其功能為將 <code>ptr2</code> 接在 <code>ptr1</code> 之後並回傳串接後的串列頭指標（若 <code>ptr1</code> 為空則回傳 <code>ptr2</code>）。若 <code>ptr1</code> 有 m 個節點、<code>ptr2</code> 有 n 個節點（m &gt; 0, n &gt; 0），該函數的時間複雜度為何？（單選題）",
    "opts": [
      "O(1)",
      "O(m)",
      "O(n)",
      "O(m + n)"
    ],
    "exp": "concatenate 需從 ptr1 開始透過 for (temp = ptr1; temp→link; temp = temp→link) 走到 ptr1 的最後一個節點，共走訪 m 個節點，再將 temp→link = ptr2，故時間複雜度為 O(m)（即 O(length of list ptr1)）。"
  },
  {
    "q": 14, "score": 1, "ans": "C",
    "text": "在執行 <code>concatenate(ptr1, ptr2)</code>（將 <code>ptr2</code> 串接到非空串列 <code>ptr1</code> 的尾端）之後，關於記憶體與指標結構的變化，下列敘述何者正確？（單選題）",
    "opts": [
      "函數會複製一份 <code>ptr2</code> 的所有節點並配置新記憶體，因此原本的 <code>ptr1</code> 串列不會受到影響。",
      "執行完畢後，<code>ptr2</code> 會自動被設為 <code>NULL</code>，以避免產生迷途指標 (dangling pointer)。",
      "<code>ptr1</code> 所指向的串列結構會被永久修改（尾端節點指向 <code>ptr2</code> 的首節點），且未配置任何新節點。",
      "若 <code>ptr1</code> 與 <code>ptr2</code> 指向同一條串列，呼叫 <code>concatenate(ptr1, ptr1)</code> 仍會維持為一個具有 <code>NULL</code> 結尾的 chain。"
    ],
    "exp": "concatenate 直接修改 ptr1 最後一個節點的 link 指向 ptr2，因此 ptr1 被永久改變且不配置新節點；若 ptr1 與 ptr2 相同，會使尾節點指向首節點而形成環狀串列。"
  },

  # Unit 3: Dynamically Linked Stacks and Queues (7: 3E, 2M, 2H)
  {
    "q": 15, "score": 1, "ans": "A",
    "text": "當系統中需要同時維護多個堆疊 (Stacks) 與多個佇列 (Queues) 時，相較於使用一維陣列循序表示，採用「動態鏈結串列 (Dynamically Linked Stacks and Queues)」的主要優勢為何？（單選題）",
    "opts": [
      "只要系統堆積區仍有可用記憶體，各堆疊與佇列即可自由成長，不需為了騰出空間而搬移資料。",
      "每個堆疊與佇列皆不需額外維護 <code>top</code>、<code>front</code> 或 <code>rear</code> 等指標變數。",
      "可直接在 O(1) 時間內隨機存取任一堆疊正中央的元素。",
      "每個節點只儲存資料項目，完全不需要指標欄位，因此空間利用率達到 100%。"
    ],
    "exp": "多堆疊／多佇列若用連續陣列實作，當某個堆疊滿而其他仍有空間時需耗時搬移資料；改用動態鏈結串列則只要尚有可用記憶體即可繼續操作，無需搬移資料。"
  },
  {
    "q": 16, "score": 1, "ans": "D",
    "text": "在動態鏈結堆疊 (Linked Stack) 中，執行 Push 操作 <code>void add(stack_pointer *top, element item)</code> 將新節點 <code>temp</code> 加入堆疊頂端時，下列哪一組指標連接步驟正確？（單選題）",
    "opts": [
      "<code>*top = temp; temp→link = *top;</code>",
      "<code>temp→link = (*top)→link; *top = temp;</code>",
      "<code>(*top)→link = temp; *top = temp;</code>",
      "<code>temp→link = *top; *top = temp;</code>"
    ],
    "exp": "Push 時需先讓新節點 temp→link 指向原本的 *top（即使原本堆疊為空、*top 為 NULL 也成立），再將 *top 更新為 temp。"
  },
  {
    "q": 17, "score": 1, "ans": "B",
    "text": "在動態鏈結佇列 (Linked Queue) 中，為了讓加入 (enqueue) 與刪除 (dequeue) 操作皆能在 O(1) 時間內完成，指標 <code>front</code> 與 <code>rear</code> 應分別負責哪一端的操作？（單選題）",
    "opts": [
      "從 <code>front</code> 加入新節點，從 <code>rear</code> 刪除節點。",
      "從 <code>rear</code> 加入新節點，從 <code>front</code> 刪除節點。",
      "加入與刪除皆在 <code>front</code> 端進行，<code>rear</code> 僅用於計算佇列長度。",
      "加入與刪除皆在 <code>rear</code> 端進行，<code>front</code> 僅用於檢查佇列是否為空。"
    ],
    "exp": "單向鏈結串列的連結方向由 front 指向 rear，因此從 front 刪除只需將 front 移往 front→link（O(1)），從 rear 加入只需將 rear→link 指向新節點並更新 rear（O(1)）。若從 rear 刪除則需走訪找前驅節點，無法 O(1) 完成。"
  },
  {
    "q": 18, "score": 1, "ans": "C",
    "text": "觀察動態鏈結佇列的加入函數 <code>void addq(queue_pointer *front, queue_pointer *rear, element item)</code>：<pre>temp→item = item;\ntemp→link = NULL;\nif (*front) (*rear)→link = temp;\nelse *front = temp;\n*rear = temp;</pre>當原本的佇列為「空佇列」（<code>*front == NULL</code> 且 <code>*rear == NULL</code>）時，執行 <code>addq</code> 後 <code>*front</code> 與 <code>*rear</code> 的狀態為何？（單選題）",
    "opts": [
      "<code>*front</code> 仍為 <code>NULL</code>，<code>*rear</code> 指向 <code>temp</code>。",
      "<code>*front</code> 指向 <code>temp</code>，<code>*rear</code> 仍為 <code>NULL</code>。",
      "<code>*front</code> 與 <code>*rear</code> 皆指向新節點 <code>temp</code>，且 <code>temp→link</code> 為 <code>NULL</code>。",
      "程式會因為嘗試對 <code>*rear</code> 取值而發生記憶體區段錯誤 (segmentation fault)。"
    ],
    "exp": "當 *front 為 NULL 時，if (*front) 為假，進入 else 分支執行 *front = temp;，接著執行 *rear = temp;，使 *front 與 *rear 同時指向唯一的節點 temp。"
  },
  {
    "q": 19, "score": 1, "ans": "A",
    "text": "考慮動態鏈結佇列的刪除函數 <code>element deleteq(queue_pointer *front)</code>：<pre>queue_pointer temp = *front;\nelement item;\nif (IS_EMPTY(*front)) { fprintf(stderr, \"The queue is empty\\n\"); exit(1); }\nitem = temp→item;\n*front = temp→link;\nfree(temp);\nreturn item;</pre>若佇列中原本「只有 1 個節點」（<code>*front == *rear != NULL</code>），呼叫 <code>deleteq(&amp;front)</code> 之後，<code>front</code> 與 <code>rear</code> 的值分別為何？（單選題）",
    "opts": [
      "<code>front</code> 變為 <code>NULL</code>，而 <code>rear</code> 仍指向已被 <code>free</code> 的舊節點位址（形成迷途指標）。",
      "<code>front</code> 與 <code>rear</code> 皆自動變為 <code>NULL</code>。",
      "<code>front</code> 仍指向舊節點位址，<code>rear</code> 變為 <code>NULL</code>。",
      "<code>deleteq</code> 會判定佇列為空並呼叫 <code>exit(1)</code>。"
    ],
    "exp": "由於 temp→link 為 NULL，執行 *front = temp→link 後 front 會變成 NULL；但此版本 deleteq 並未傳入 rear 指標，因此 rear 仍保留原位址（但後續 addq 判斷 if (*front) 為假時會正確覆寫 *rear = temp）。"
  },
  {
    "q": 20, "score": 1, "ans": "D",
    "text": "若要使用動態鏈結串列同時表示最多 10 個堆疊與 10 個佇列，下列哪一組全域指標陣列宣告最符合需求？（單選題）",
    "opts": [
      "<code>stack_pointer top[10], bottom[10]; queue_pointer front[10];</code>",
      "<code>stack_pointer top; queue_pointer front, rear;</code>",
      "<code>stack_pointer top[10]; queue_pointer rear[10];</code>",
      "<code>stack_pointer top[10]; queue_pointer front[10], rear[10];</code>"
    ],
    "exp": "每個鏈結堆疊只需 1 個 top 指標，故 10 個堆疊宣告 top[10]；每個鏈結佇列需 front 與 rear 兩個指標以維持 O(1) 操作，故 10 個佇列宣告 front[10] 與 rear[10]。"
  },
  {
    "q": 21, "score": 1, "ans": "B",
    "text": "在動態鏈結堆疊的 Pop 操作 <code>element delete(stack_pointer *top)</code> 中，為何必須使用一個暫存指標 <code>temp = *top</code>，而不能直接先執行 <code>free(*top); *top = (*top)→link;</code>？（單選題）",
    "opts": [
      "因為 <code>free()</code> 函數不接受雙重指標解參考後的參數。",
      "因為一旦先執行 <code>free(*top)</code>，該節點記憶體已被釋放，再存取 <code>(*top)→link</code> 屬於存取已釋放記憶體的未定義行為。",
      "因為直接執行 <code>*top = (*top)→link</code> 會導致堆疊中所有節點一併被釋放。",
      "因為必須先將 <code>temp→link</code> 設為 <code>NULL</code> 才能呼叫 <code>free()</code>。"
    ],
    "exp": "若先 free(*top)，原頂端節點的記憶體已歸還系統，此時再讀取 (*top)→link 來更新 *top 會讀取到無效／已釋放的記憶體，故須先以 temp 記住原頂端位址，更新 *top = temp→link 後再 free(temp)。"
  },

  # Unit 4: Polynomials (8: 3E, 3M, 2H)
  {
    "q": 22, "score": 1, "ans": "C",
    "text": "使用單向鏈結串列表示多項式 A(x) = a<sub>m−1</sub>x<sup>e<sub>m−1</sub></sup> + … + a<sub>0</sub>x<sup>e<sub>0</sub></sup> 時，下列關於節點欄位與排列規則的敘述何者正確？（單選題）",
    "opts": [
      "連同係數為 0 的項也必須建立節點儲存，以維持指數的連續性。",
      "各節點通常依照指數由小到大遞增排列（e<sub>0</sub> &lt; e<sub>1</sub> &lt; … &lt; e<sub>m−1</sub>）。",
      "每個節點儲存非零項的係數 (coef)、指數 (expon) 與指標 (link)，且通常依指數由大到小遞減排列（e<sub>m−1</sub> &gt; e<sub>m−2</sub> &gt; … &gt; e<sub>0</sub> ≥ 0）。",
      "零多項式 (Zero polynomial) 在無標頭節點的單向鏈結串列中，必須以一個係數為 0、指數為 0 的節點表示。"
    ],
    "exp": "鏈結串列表示多項式僅儲存非零係數項，每個節點含 coef、expon、link，且指數依嚴格遞減順序排列（e_{m-1} > ... > e_0 >= 0）；無標頭節點時零多項式以 NULL 表示。"
  },
  {
    "q": 23, "score": 1, "ans": "A",
    "text": "在多項式加法演算法 <code>padd(poly_pointer a, poly_pointer b)</code> 中，建立結果串列時會先配置一個暫時的起始空節點（<code>rear = malloc(...); front = rear;</code>），並在迴圈結束後執行 <code>temp = front; front = front→link; free(temp);</code>。這樣設計的主要目的為何？（單選題）",
    "opts": [
      "讓 <code>attach</code> 函數在加入第一項時不需特別判斷結果串列是否為空，簡化指標操作邏輯。",
      "用來儲存多項式相加後的總項數與最高次方資訊。",
      "用來避免兩個多項式指數相同且係數相加為 0 時產生記憶體洩漏。",
      "用來將結果串列自動轉換成環狀鏈結串列。"
    ],
    "exp": "預先配置一個虛擬起始節點讓 rear 恆指向有效節點，如此每次呼叫 attach 皆可直接執行 (*ptr)→link = temp; *ptr = temp;，無需在每次 attach 時檢查是否為第一個節點，最後再移除該多餘起始節點即可。"
  },
  {
    "q": 24, "score": 1, "ans": "B",
    "text": "已知多項式 A(x) 有 m 個非零項，B(x) 有 n 個非零項。在演算法 <code>padd(a, b)</code> 執行過程中，最差情況下的「指數比較次數 (exponent comparisons)」與「新節點建立數 (creation of new nodes)」分別為何？（單選題）",
    "opts": [
      "比較次數為 m × n；新節點數為 max(m, n)。",
      "比較次數為 m + n − 1；新節點數為 m + n。",
      "比較次數為 min(m, n)；新節點數為 m + n − 1。",
      "比較次數為 m + n；新節點數為 min(m, n)。"
    ],
    "exp": "當 A 與 B 的指數交錯排列（如 e_{m-1} > f_{m-1} > e_{m-2} > ...）時，每次比較僅消耗一個節點，直到其中一條剩最後一項並與另一條最後一項比較，共需 m + n − 1 次比較；且因無同次項抵銷，最多建立 m + n 個新節點，總時間複雜度為 O(m + n)。"
  },
  {
    "q": 25, "score": 1, "ans": "D",
    "text": "若將多項式改以「無標頭節點的環狀鏈結串列 (Circularly Linked List without head node)」表示，例如 ptr = 3x<sup>14</sup> + 2x<sup>8</sup> + 1，則哪一個特例處理起來會變得較為麻煩，進而促使我們引入「標頭節點 (head node)」？（單選題）",
    "opts": [
      "常數項（指數為 0）的表示。",
      "負係數項的加法運算。",
      "單項多項式（僅有 1 個非零項）的表示。",
      "零多項式 (Zero polynomial) 的表示與環狀走訪終止條件。"
    ],
    "exp": "在沒有標頭節點的環狀串列中，零多項式必須作為特例（NULL）單獨判斷；若為每個多項式加入一個標頭節點（expon 設為 -1），則零多項式只需讓標頭節點的 link 指向自己即可，統一了處理邏輯。"
  },
  {
    "q": 26, "score": 1, "ans": "C",
    "text": "在具有標頭節點 (head node) 的環狀鏈結串列多項式表示法中（假設標頭節點之 <code>expon = -1</code>，且所有有效項指數皆 ≥ 0），下列敘述何者正確？（單選題）",
    "opts": [
      "標頭節點的 <code>coef</code> 欄位必須儲存該多項式的總項數，否則 <code>cpadd</code> 無法運作。",
      "若是零多項式，其環狀鏈結串列完全不包含任何節點（指標為 <code>NULL</code>）。",
      "標頭節點的 <code>coef</code> 欄位值無關緊要，且在 <code>cpadd(a, b)</code> 中當 <code>a</code> 與 <code>b</code> 同時走回各自的標頭節點（<code>expon == -1</code> 且 <code>starta == a</code>）時即結束迴圈。",
      "由於多了標頭節點，使用 <code>cerase</code> 釋放整個多項式串列的時間複雜度會退化為 O(n)。"
    ],
    "exp": "帶標頭節點的環狀多項式中，標頭節點的 coef 與原始 expon 值無關緊要（cpadd 中設 d→expon = -1 作為哨兵），零多項式包含 1 個指向自己的標頭節點，且 cerase 仍可在 O(1) 時間內釋放整條串列。"
  },
  {
    "q": 27, "score": 1, "ans": "A",
    "text": "追蹤以下帶標頭節點之環狀多項式加法 <code>cpadd(a, b)</code> 的核心迴圈（<code>starta = a; a = a→link; b = b→link; d = get_node(); d→expon = -1; lastd = d;</code>）：<pre>do {\n  switch (COMPARE(a→expon, b→expon)) {\n    case -1: attach(b→coef, b→expon, &amp;lastd); b = b→link; break;\n    case  0: if (starta == a) done = TRUE;\n             else { sum = a→coef + b→coef;\n                    if (sum) attach(sum, a→expon, &amp;lastd);\n                    a = a→link; b = b→link; }\n             break;\n    case  1: attach(a→coef, a→expon, &amp;lastd); a = a→link; break;\n  }\n} while (!done);\nlastd→link = d;</pre>當多項式 A(x) 已經走訪完所有有效項、指標 <code>a</code> 回到 A 的標頭節點（<code>a == starta</code>，其 <code>a→expon == -1</code>），而多項式 B(x) 尚有常數項 <code>5x<sup>0</sup></code>（<code>b→expon == 0</code>）未處理時，迴圈會進入哪一個 <code>case</code>？（單選題）",
    "opts": [
      "<code>case -1</code>，將 B 的 <code>5x<sup>0</sup></code> 接到結果串列，並將 <code>b</code> 移往下一節點。",
      "<code>case 0</code>，因為 <code>starta == a</code> 成立，直接設定 <code>done = TRUE</code> 結束迴圈。",
      "<code>case 1</code>，將 A 的標頭節點複製到結果串列中。",
      "會陷入無窮迴圈，因為 <code>a</code> 永遠不會再移動。"
    ],
    "exp": "此時 a→expon 為 -1，而 b→expon 為 0（大於 -1），故 COMPARE(-1, 0) 回傳 -1，進入 case -1 把 B 的剩餘項全部接完；直到 b 也回到 B 的標頭節點（b→expon == -1）時，COMPARE(-1, -1) 才會回傳 0 並觸發 starta == a 使 done = TRUE。"
  },
  {
    "q": 28, "score": 1, "ans": "D",
    "text": "在環狀鏈結串列中，若將串列外部指標 <code>ptr</code> 指向串列的「最後一個節點」（而非第一個節點），則在串列前端 (front) 與尾端 (rear) 插入新節點 <code>node</code> 的時間複雜度分別為何？（單選題）",
    "opts": [
      "前端插入為 O(1)，尾端插入為 O(n)。",
      "前端插入為 O(n)，尾端插入為 O(1)。",
      "前端插入與尾端插入皆為 O(n)。",
      "前端插入與尾端插入皆為 O(1)。"
    ],
    "exp": "當 ptr 指向最後一個節點時，(*ptr)→link 即為第一個節點。前端插入只需 node→link = (*ptr)→link; (*ptr)→link = node;（O(1)）；尾端插入只需在前端插入後再加一句 *ptr = node;（同樣為 O(1)）。"
  },
  {
    "q": 29, "score": 1, "ans": "B",
    "text": "觀察以下計算環狀鏈結串列長度的函數 <code>int length(list_pointer ptr)</code>：<pre>int length(list_pointer ptr) {\n  list_pointer temp;\n  int count = 0;\n  if (ptr) {\n    temp = ptr;\n    do {\n      count++;\n      temp = temp→link;\n    } while (temp != ptr);\n  }\n  return count;\n}</pre>若此函數用來計算「帶有 1 個標頭節點 (head node) 的環狀多項式」的節點數，當該多項式為「零多項式」時，<code>length(ptr)</code> 的回傳值為何？（單選題）",
    "opts": [
      "<code>0</code>",
      "<code>1</code>",
      "<code>2</code>",
      "會產生無窮迴圈"
    ],
    "exp": "帶標頭節點的零多項式仍有 1 個標頭節點（ptr != NULL 且 ptr→link == ptr），do-while 迴圈會執行 1 次後因 temp == ptr 終止，回傳 1。"
  },

  # Unit 5: Available List (4: 1E, 2M, 1H)
  {
    "q": 30, "score": 1, "ans": "C",
    "text": "關於「可用空間串列 (Available List，簡稱 <code>avail</code> list)」的維護目的與基本結構，下列敘述何者正確？（單選題）",
    "opts": [
      "<code>avail</code> 串列必須維護為一個雙向環狀串列，才能在 O(1) 時間內取得節點。",
      "<code>avail</code> 串列的初始值必須設定為一個預先配置好 100 個節點的串列，不能為 <code>NULL</code>。",
      "<code>avail</code> 串列是以單向 chain 串接已釋放（不再使用）的節點，供後續需要新節點時重複使用，以減少頻繁呼叫 <code>malloc</code> 與 <code>free</code>。",
      "一旦節點被放入 <code>avail</code> 串列，其記憶體就已經歸還給作業系統的堆積區 (heap)。"
    ],
    "exp": "avail list 是由應用程式自行維護的已釋放節點單向 chain（初始 avail = NULL），透過 get_node 與 ret_node 重複利用節點，避免頻繁系統配置釋放，並支援 O(1) 清除環狀串列。"
  },
  {
    "q": 31, "score": 1, "ans": "A",
    "text": "觀察向可用空間串列索取節點的函數 <code>poly_pointer get_node(void)</code>：<pre>poly_pointer get_node(void) {\n  poly_pointer node;\n  if (avail) {\n    node = avail;\n    avail = avail→link;\n  } else {\n    node = (poly_pointer) malloc(sizeof(poly_node));\n    if (IS_FULL(node)) { fprintf(stderr, \"The memory is full\\n\"); exit(1); }\n  }\n  return node;\n}</pre>下列關於 <code>get_node</code> 運作機制的敘述何者正確？（單選題）",
    "opts": [
      "只有當 <code>avail == NULL</code>（可用空間串列為空）時，才會呼叫 <code>malloc</code> 配置新節點。",
      "每次呼叫 <code>get_node</code> 都會先呼叫 <code>malloc</code>，若失敗才改從 <code>avail</code> 串列取得節點。",
      "從 <code>avail</code> 串列取得節點時，是從串列的最後一個節點取出。",
      "<code>get_node</code> 會自動將回傳節點的 <code>link</code> 欄位清空為 <code>NULL</code>。"
    ],
    "exp": "get_node 優先檢查 avail 是否非空，若非空則從 avail 前端取出第一個節點並更新 avail = avail→link；僅在 avail 為空時才呼叫 malloc。"
  },
  {
    "q": 32, "score": 1, "ans": "D",
    "text": "考慮歸還單一節點至可用空間串列的函數 <code>void ret_node(poly_pointer ptr)</code>：<pre>void ret_node(poly_pointer ptr) {\n  ptr→link = avail;\n  avail = ptr;\n}</pre>若原本 <code>avail</code> 串列依序為 <code>N1 → N2 → NULL</code>，執行 <code>ret_node(P)</code> 後，<code>avail</code> 串列的順序與時間複雜度分別為何？（單選題）",
    "opts": [
      "<code>N1 → N2 → P → NULL</code>，時間複雜度為 O(n)。",
      "<code>N1 → P → N2 → NULL</code>，時間複雜度為 O(n)。",
      "<code>P → N1 → N2 → NULL</code>，時間複雜度為 O(n)。",
      "<code>P → N1 → N2 → NULL</code>，時間複雜度為 O(1)。"
    ],
    "exp": "ret_node 直接將 ptr 插入到 avail 串列的最前端（O(1) 時間），因此新串列順序為 P → N1 → N2 → NULL。"
  },
  {
    "q": 33, "score": 1, "ans": "B",
    "text": "追蹤以下在 O(1) 時間內清除環狀鏈結串列的函數 <code>void cerase(poly_pointer *ptr)</code>：<pre>void cerase(poly_pointer *ptr) {\n  poly_pointer temp;\n  if (*ptr) {\n    temp = (*ptr)→link;\n    (*ptr)→link = avail;\n    avail = temp;\n    *ptr = NULL;\n  }\n}</pre>假設原本環狀串列 <code>*ptr</code> 有 3 個節點（<code>*ptr</code> 指向節點 C，且節點連結順序為 <code>C → A → B → C</code>），而 <code>avail</code> 原本為 <code>X → NULL</code>。執行 <code>cerase(&amp;ptr)</code> 之後，<code>avail</code> 串列的節點順序為何？（單選題）",
    "opts": [
      "<code>C → A → B → X → NULL</code>",
      "<code>A → B → C → X → NULL</code>",
      "<code>X → A → B → C → NULL</code>",
      "<code>A → B → C → NULL</code>（節點 X 會遺失）"
    ],
    "exp": "temp 指向 (*ptr)→link 即節點 A；接著 (*ptr)→link = avail 使節點 C 指向 X；最後 avail = temp 使 avail 指向 A。因此整條鏈結變成 A → B → C → X → NULL，且未遺失任何節點。"
  },

  # Unit 6: Sparse Matrices Linked Representation (6: 2E, 2M, 2H)
  {
    "q": 34, "score": 1, "ans": "C",
    "text": "在稀疏矩陣 (Sparse Matrix) 的「鏈結表示法 (Linked Representation)」中，為何不適合只用單純的陣列表示法，而改用每列與每行各自構成環狀鏈結串列的設計？（單選題）",
    "opts": [
      "因為陣列表示法完全無法儲存負數元素。",
      "因為鏈結表示法在存取任意 (i, j) 元素時皆可保證在 O(1) 時間內完成。",
      "因為在矩陣運算過程中，非零項的數量經常會動態改變，且許多矩陣僅作為中間運算結果，鏈結表示法可避免搬移資料。",
      "因為鏈結表示法不需儲存每個非零元素的列索引 (row) 與行索引 (col)。"
    ],
    "exp": "循序陣列表示法在矩陣加減乘運算後非零項數量變動時需頻繁搬移資料或重新配置空間；鏈結表示法將每列與每行組織為帶標頭節點的環狀串列，可彈性地增刪非零項目。"
  },
  {
    "q": 35, "score": 1, "ans": "A",
    "text": "若一個稀疏矩陣有 r 列 (rows)、c 行 (columns) 與 t 個非零項 (nonzero terms)，在教材的稀疏矩陣鏈結表示法中，總共需要配置多少個「標頭節點 (head nodes)」？（含矩陣維度主標頭節點與各列／行共用標頭節點）（單選題）",
    "opts": [
      "<code>max(r, c) + 1</code> 個（<code>max(r, c)</code> 個列／行共用標頭節點，加上 1 個儲存矩陣維度與非零項總數的主標頭節點）。",
      "<code>r + c</code> 個。",
      "<code>r × c</code> 個。",
      "<code>t + 1</code> 個。"
    ],
    "exp": "第 i 個標頭節點 hdnode[i] 同時作為第 i 列與第 i 行的標頭節點，故列／行標頭節點共需 max(r, c) 個；另需 1 個儲存 (num_rows, num_cols, num_terms) 的主標頭節點將所有標頭節點串成環狀，合計 max(r, c) + 1 個。"
  },
  {
    "q": 36, "score": 1, "ans": "D",
    "text": "觀察稀疏矩陣鏈結表示法的節點結構定義：<pre>typedef enum {head, entry} tagfield;\ntypedef struct matrix_node *matrix_pointer;\ntypedef struct entry_node { int row; int col; int value; };\ntypedef struct matrix_node {\n  matrix_pointer down;\n  matrix_pointer right;\n  tagfield tag;\n  union {\n    matrix_pointer next;\n    entry_node entry;\n  } u;\n};</pre>關於 <code>head node</code>（<code>tag == head</code>）與 <code>entry node</code>（<code>tag == entry</code>）各指標欄位的用途，下列敘述何者正確？（單選題）",
    "opts": [
      "在 <code>entry node</code> 中，<code>down</code> 串接同一列 (row) 的下一個元素，<code>right</code> 串接同一行 (column) 的下一個元素。",
      "在 <code>head node</code> 中，<code>u.next</code> 負責串接該列的第一個非零元素。",
      "在 <code>entry node</code> 中，<code>u.next</code> 用來指向下一個非零元素，因此 <code>down</code> 與 <code>right</code> 皆為空。",
      "在 <code>head node</code> 中，<code>down</code> 串接同一行的元素、<code>right</code> 串接同一列的元素，而 <code>u.next</code> 用於將所有 <code>head node</code> 串成一個環狀串列。"
    ],
    "exp": "無論 head node 或 entry node，down 皆向下串接同一行 (column) 元素，right 皆向右串接同一列 (row) 元素；而 union u 在 head node 時使用 u.next 串接下一個 head node，在 entry node 時使用 u.entry 儲存 (row, col, value)。"
  },
  {
    "q": 37, "score": 1, "ans": "B",
    "text": "在稀疏矩陣讀取函數 <code>mread(void)</code> 建立環狀鏈結結構的過程中，當逐筆讀入非零項並將其串接到對應的行串列 (column list) 時，程式利用了哪一個欄位來暫存「該行目前的最後一個節點位址」，以達成 O(1) 尾端插入？（單選題）",
    "opts": [
      "<code>hdnode[col]→down</code>",
      "<code>hdnode[col]→u.next</code>",
      "<code>hdnode[col]→right</code>",
      "<code>hdnode[col]→u.entry.col</code>"
    ],
    "exp": "在 mread 讀入非零項的迴圈中，所有 head node 尚未透過 u.next 彼此串接，因此程式巧妙利用 hdnode[col]→u.next 暫存該 column 目前的最後一個節點（透過 hdnode[col]→u.next→down = temp; hdnode[col]→u.next = temp;），等全部項讀完後才將各 column 封閉並把 head node 串接起來。"
  },
  {
    "q": 38, "score": 1, "ans": "C",
    "text": "若一個稀疏矩陣具有 r 列、c 行與 t 個非零項，則讀取並建立鏈結稀疏矩陣的函數 <code>mread</code>，以及釋放整個鏈結稀疏矩陣的函數 <code>merase</code>，兩者的時間複雜度分別為何？（單選題）",
    "opts": [
      "<code>mread</code> 為 O(r × c)；<code>merase</code> 為 O(t)。",
      "<code>mread</code> 為 O(t)；<code>merase</code> 為 O(r + c)。",
      "<code>mread</code> 為 O(max(r, c) + t)；<code>merase</code> 為 O(r + c + t)。",
      "<code>mread</code> 為 O(r + c + t)；<code>merase</code> 為 O(1)。"
    ],
    "exp": "mread 需初始化 max(r, c) 個 head node 並讀入 t 個非零項，故時間複雜度為 O(max(r, c) + t)；merase 逐列釋放 t 個 entry node 以及所有 head node，時間複雜度為 O(r + c + t)（註：若搭配 avail list 與 cerase 可將每一列串列在 O(1) 時間內整體歸還 avail list）。"
  },
  {
    "q": 39, "score": 1, "ans": "A",
    "text": "在列印稀疏矩陣的函數 <code>mwrite(matrix_pointer node)</code> 中，外層迴圈執行 <code>for (i = 0; i &lt; node→u.entry.row; i++)</code>，內層迴圈從 <code>temp = head→right</code> 開始走訪該列。內層迴圈終止並切換到下一列（<code>head = head→u.next</code>）的條件為何？（單選題）",
    "opts": [
      "<code>temp == head</code>",
      "<code>temp == NULL</code>",
      "<code>temp == node</code>",
      "<code>temp→right == NULL</code>"
    ],
    "exp": "每一列都是一個帶有標頭節點 head 的環狀鏈結串列，該列最後一個 entry node 的 right 指標會指回 head，因此內層迴圈條件為 temp != head。"
  },

  # Unit 7: Equivalence Relations (5: 2E, 2M, 1H)
  {
    "q": 40, "score": 1, "ans": "D",
    "text": "在數學與資料結構中，集合 S 上的一個關係「≡」被稱為等價關係 (Equivalence Relation)，若且唯若該關係在 S 上同時滿足哪三個性質？（單選題）",
    "opts": [
      "反身性 (Reflexive)、反對稱性 (Antisymmetric)、遞移性 (Transitive)。",
      "對稱性 (Symmetric)、非遞移性 (Intransitive)、分配性 (Distributive)。",
      "反身性 (Reflexive)、結合性 (Associative)、交換性 (Commutative)。",
      "反身性 (Reflexive)、對稱性 (Symmetric)、遞移性 (Transitive)。"
    ],
    "exp": "等價關係的定義為同時具備：1. 反身性（x ≡ x）、2. 對稱性（若 x ≡ y 則 y ≡ x）、3. 遞移性（若 x ≡ y 且 y ≡ z 則 x ≡ z）。"
  },
  {
    "q": 41, "score": 1, "ans": "B",
    "text": "在尋找等價類 (Equivalence Classes) 的兩階段演算法中，Phase 1（輸入並儲存等價配對 <code>&lt;i, j&gt;</code>）針對每一組讀入的 <code>i ≡ j</code>，為何需要配置「兩個」新節點，分別插入到 <code>seq[i]</code> 與 <code>seq[j]</code> 的串列前端？（單選題）",
    "opts": [
      "為了滿足反身性 (Reflexive)，確保每個元素都能指向自己。",
      "為了滿足對稱性 (Symmetric)，使得無論從 <code>i</code> 或從 <code>j</code> 開始走訪，都能找到彼此的關聯。",
      "為了將 <code>seq[i]</code> 與 <code>seq[j]</code> 串接成雙向鏈結串列。",
      "為了計算每個元素在輸入資料中出現的總次數。"
    ],
    "exp": "因為等價關係具有對稱性（i ≡ j 隱含 j ≡ i），在 Phase 1 將 j 插入 seq[i] 前端，同時將 i 插入 seq[j] 前端，Phase 2 走訪時才能確保不遺漏任何方向的連結。"
  },
  {
    "q": 42, "score": 1, "ans": "C",
    "text": "假設系統有 6 個編號 0 至 5 的元素，初始化 <code>seq[0..5] = NULL</code>。在 Phase 1 依序讀入等價配對：<code>0 ≡ 4</code>、<code>3 ≡ 1</code>、<code>3 ≡ 5</code>、<code>4 ≡ 2</code>（每次皆插入到串列最前端）。Phase 1 結束後，串列 <code>seq[4]</code> 與 <code>seq[3]</code> 的內容由前到後依序為何？（單選題）",
    "opts": [
      "<code>seq[4]</code> 為 <code>0 → 2 → NULL</code>；<code>seq[3]</code> 為 <code>1 → 5 → NULL</code>。",
      "<code>seq[4]</code> 為 <code>2 → NULL</code>；<code>seq[3]</code> 為 <code>5 → NULL</code>。",
      "<code>seq[4]</code> 為 <code>2 → 0 → NULL</code>；<code>seq[3]</code> 為 <code>5 → 1 → NULL</code>。",
      "<code>seq[4]</code> 為 <code>4 → 2 → 0 → NULL</code>；<code>seq[3]</code> 為 <code>3 → 5 → 1 → NULL</code>。"
    ],
    "exp": "讀入 0≡4 時，0 插入 seq[4] 前端（seq[4]: 0→NULL）；讀入 3≡1 時，1 插入 seq[3] 前端（seq[3]: 1→NULL）；讀入 3≡5 時，5 插入 seq[3] 前端（seq[3]: 5→1→NULL）；讀入 4≡2 時，2 插入 seq[4] 前端（seq[4]: 2→0→NULL）。"
  },
  {
    "q": 43, "score": 1, "ans": "A",
    "text": "在尋找等價類的 Phase 2 演算法中，陣列 <code>short int out[MAX_SIZE]</code> 與指標 <code>top</code> 分別扮演什麼角色？（單選題）",
    "opts": [
      "<code>out[j]</code> 記錄編號 <code>j</code> 是否「尚未輸出」（<code>TRUE</code> 表示尚未輸出，<code>FALSE</code> 表示已輸出過）；<code>top</code> 作為鏈結堆疊的頂端指標，用來暫存待展開鄰居的已輸出節點。",
      "<code>out[j]</code> 儲存編號 <code>j</code> 所屬的等價類編號；<code>top</code> 指向目前等價類的最大元素。",
      "<code>out[j]</code> 為 <code>TRUE</code> 表示元素 <code>j</code> 已經輸出完畢；<code>top</code> 為佇列的尾端指標。",
      "<code>out[j]</code> 記錄 <code>seq[j]</code> 的串列長度；<code>top</code> 用於計數總共有幾個等價類。"
    ],
    "exp": "初始化時所有 out[i] = TRUE（表示尚未輸出）。當輸出元素 j 時設 out[j] = FALSE，並將該節點（利用其既有記憶體，不額外 malloc）串入 top 所指的堆疊中，以便後續透過遞移性展開 seq[top→data]。"
  },
  {
    "q": 44, "score": 1, "ans": "D",
    "text": "在尋找等價類的 Phase 2 程式碼片段中：<pre>if (out[j]) {\n  printf(\"%5d\", j); out[j] = FALSE;\n  y = x→link; x→link = top; top = x; x = y;\n}\nelse x = x→link;</pre>這段程式直接修改原本 <code>seq</code> 串列中節點 <code>x</code> 的 <code>link</code> 欄位，將 <code>x</code> 推入堆疊 <code>top</code> 中。這樣做的設計巧思為何？（單選題）",
    "opts": [
      "可以同時將該等價類的元素依照由小到大的順序排序。",
      "可以保留原本 <code>seq</code> 串列的完整結構，方便後續重複查詢。",
      "可以讓演算法在 O(1) 時間內完成所有等價類的分類。",
      "直接重複利用 Phase 1 已配置的節點空間作為堆疊節點，在 Phase 2 過程中完全不需額外呼叫 <code>malloc</code> 配置記憶體。"
    ],
    "exp": "因為每個節點在 Phase 2 走訪過後便不再需要留在 seq 串列中，直接先用 y 記住 x→link，再將 x→link = top; top = x;，即可在零額外記憶體配置下維護待展開的堆疊。"
  },

  # Unit 8: Doubly Linked Lists (6: 2E, 2M, 2H -> adjust to 5: 1E, 2M, 2H to match table 50 total)
  {
    "q": 45, "score": 1, "ans": "B",
    "text": "關於「雙向鏈結串列 (Doubly Linked List)」的節點結構與基本特性，下列敘述何者正確？（單選題）",
    "opts": [
      "每個節點至少包含兩個欄位：資料欄位 (item) 與單一雙向指標 (link)。",
      "每個節點至少包含三個欄位：左連結 (llink)、資料欄位 (item) 與右連結 (rlink)，克服了單向串列只能朝單一方向移動的缺點。",
      "在雙向鏈結串列中，插入與刪除節點所需修改的指標數量比單向鏈結串列少。",
      "雙向鏈結串列不允許加入標頭節點 (head node)，否則會破壞對稱性。"
    ],
    "exp": "雙向鏈結串列每個節點至少有 llink、item、rlink 三個欄位，可雙向移動；代價是每個節點需多存一個指標，且插入／刪除時需修改的指標數較多。"
  },
  {
    "q": 46, "score": 1, "ans": "C",
    "text": "在一個「帶有標頭節點的空雙向環狀鏈結串列 (Empty doubly linked circular list with head node)」中，假設 <code>ptr</code> 指向該標頭節點，則下列哪一組指標狀態完全正確？（單選題）",
    "opts": [
      "<code>ptr→llink == NULL</code> 且 <code>ptr→rlink == NULL</code>",
      "<code>ptr→llink == ptr</code> 且 <code>ptr→rlink == NULL</code>",
      "<code>ptr→llink == ptr</code> 且 <code>ptr→rlink == ptr</code>",
      "<code>ptr == NULL</code>"
    ],
    "exp": "在帶標頭節點的雙向環狀串列中，當串列為空時，僅存在標頭節點本身，且其 llink 與 rlink 皆指回自己（ptr→llink == ptr 且 ptr→rlink == ptr）。"
  },
  {
    "q": 47, "score": 1, "ans": "A",
    "text": "在帶有標頭節點的雙向環狀鏈結串列中，假設指標 <code>ptr</code> 指向串列中的任意一個節點（包含標頭節點），則下列哪一個等式恆成立？（單選題）",
    "opts": [
      "<code>ptr == ptr→llink→rlink == ptr→rlink→llink</code>",
      "<code>ptr == ptr→llink→llink == ptr→rlink→rlink</code>",
      "<code>ptr→llink == ptr→rlink</code>",
      "<code>ptr→llink→rlink == NULL</code>"
    ],
    "exp": "雙向環狀串列中任一節點 ptr 的左鄰居之右連結（ptr→llink→rlink）與右鄰居之左連結（ptr→rlink→llink）必定指回 ptr 本身。"
  },
  {
    "q": 48, "score": 1, "ans": "D",
    "text": "考慮在雙向環狀鏈結串列中將新節點 <code>newnode</code> 插入到節點 <code>node</code> 右側的函數 <code>void dinsert(node_pointer node, node_pointer newnode)</code>：<pre>newnode→llink = node;\nnewnode→rlink = node→rlink;\nnode→rlink→llink = newnode;\nnode→rlink = newnode;</pre>若不慎將第 3 行與第 4 行的執行順序對調（先執行 <code>node→rlink = newnode;</code>，再執行 <code>node→rlink→llink = newnode;</code>），會造成什麼結果？（單選題）",
    "opts": [
      "程式依然可以正確完成雙向插入，沒有任何影響。",
      "<code>newnode→rlink</code> 會變成指向自己。",
      "原本 <code>node</code> 左側節點的 <code>rlink</code> 會被錯誤覆寫。",
      "原本 <code>node</code> 右側後繼節點的 <code>llink</code> 未被更新為指向 <code>newnode</code>，反而將 <code>newnode→llink</code> 設為 <code>newnode</code> 自己。"
    ],
    "exp": "若先執行 node→rlink = newnode，則 node→rlink 已變成 newnode，接著執行 node→rlink→llink = newnode 就等同於 newnode→llink = newnode，破壞了向左連結，且原後繼節點的 llink 仍指向 node。"
  },
  {
    "q": 49, "score": 1, "ans": "B",
    "text": "考慮雙向環狀鏈結串列的刪除函數 <code>void ddelete(node_pointer node, node_pointer deleted)</code>，其中 <code>node</code> 為標頭節點，<code>deleted</code> 為欲刪除的節點：<pre>if (node == deleted)\n  printf(\"Deletion of head node not permitted.\\n\");\nelse {\n  deleted→llink→rlink = deleted→rlink;\n  deleted→rlink→llink = deleted→llink;\n  free(deleted);\n}</pre>當串列中「除了標頭節點 <code>node</code> 外，只有 1 個資料節點 <code>deleted</code>」時，執行 <code>ddelete(node, deleted)</code> 之後，<code>node→rlink</code> 與 <code>node→llink</code> 的值為何？（單選題）",
    "opts": [
      "<code>node→rlink</code> 為 <code>NULL</code>，<code>node→llink</code> 為 <code>NULL</code>。",
      "<code>node→rlink</code> 為 <code>node</code>，<code>node→llink</code> 為 <code>node</code>。",
      "<code>node→rlink</code> 仍指向已被釋放的 <code>deleted</code>，<code>node→llink</code> 為 <code>node</code>。",
      "程式會印出 <code>Deletion of head node not permitted.</code> 並拒絕刪除。"
    ],
    "exp": "當串列只有 1 個資料節點 deleted 時，deleted→llink 為 node，deleted→rlink 也為 node。執行 deleted→llink→rlink = deleted→rlink 即 node→rlink = node；執行 deleted→rlink→llink = deleted→llink 即 node→llink = node，串列自動恢復為空的雙向環狀串列狀態，無需額外邊界條件判斷。"
  },
  {
    "q": 50, "score": 1, "ans": "C",
    "text": "綜合比較「單向鏈結串列 (Singly Linked List)」與「雙向環狀鏈結串列 (Doubly Linked Circular List with head node)」在已知節點指標 <code>target</code>（非標頭節點）情況下的刪除操作，下列敘述何者正確？（單選題）",
    "opts": [
      "兩者皆可在 O(1) 時間內直接刪除 <code>target</code>，不需從串列頭端走訪。",
      "單向鏈結串列可在 O(1) 時間內直接刪除 <code>target</code>，而雙向鏈結串列則需要 O(n) 時間。",
      "雙向鏈結串列可透過 <code>target→llink</code> 在 O(1) 時間內取得前驅節點並完成刪除；單向鏈結串列若未額外給定前驅指標，則必須從串列開頭走訪尋找前驅節點，耗費 O(n) 時間。",
      "兩者在刪除 <code>target</code> 時，都必須將 <code>target</code> 之後的所有節點資料往前搬移一格。"
    ],
    "exp": "雙向鏈結串列擁有 llink 可直接存取前驅節點，故給定目標節點指標即可 O(1) 刪除；單向鏈結串列無法往回走訪，若只給定 target 指標則必須從頭尋找其 trail 節點（O(n)）。"
  }
]

multi_questions = [
  # Unit 1: Pointers & Dynamic Memory (2: 1E, 1M)
  {
    "q": 1, "score": 2, "ans": "ACD",
    "text": "在 C 語言中，關於指標 (Pointers) 與動態記憶體配置的操作與注意事項，下列敘述哪些是正確的？（多選題）",
    "opts": [
      "<code>&amp;</code> 是取址運算子 (address operator)，<code>*</code> 是反參考運算子 (dereferencing / indirection operator)。",
      "使用 <code>malloc</code> 配置記憶體時，若系統無足夠的可用空間，<code>malloc</code> 會自動等待其他程式釋放記憶體直到成功為止。",
      "當指標沒有指向任何實際物件時，將其設定為 <code>NULL</code> 是一個安全的程式設計習慣。",
      "在進行不同型別指標之間的轉換時，應使用明確型別轉型 (explicit type cast)，例如 <code>pf = (float *) pi;</code>。",
      "呼叫 <code>free(pi)</code> 之後，仍可安全地透過 <code>*pi</code> 讀取該位址原本儲存的數值。"
    ],
    "exp": "正確為 ACD。B 錯：記憶體不足時 malloc 會回傳 NULL，不會自動等待；E 錯：free(pi) 後存取 *pi 為存取已釋放記憶體的未定義行為。"
  },
  {
    "q": 2, "score": 2, "ans": "BDE",
    "text": "假設在 C 語言中宣告 <code>int i = 10, *pi;</code> 並執行 <code>pi = &amp;i;</code>。下列哪些敘述與運算結果是正確的？（多選題）",
    "opts": [
      "<code>pi</code> 與 <code>&amp;pi</code> 代表相同的記憶體位址。",
      "執行 <code>*pi = 25;</code> 之後，變數 <code>i</code> 的值會變成 <code>25</code>。",
      "<code>&amp;(*pi)</code> 的值等於 <code>i</code> 的數值 <code>10</code>。",
      "<code>*(&amp;i)</code> 的值等於變數 <code>i</code> 的數值。",
      "若接著執行 <code>pi = NULL;</code>，變數 <code>i</code> 本身的值不會因此變成 <code>0</code>。"
    ],
    "exp": "正確為 BDE。A 錯：pi 存的是 i 的位址（&i），&pi 是指標變數 pi 自身的位址；C 錯：&(*pi) 為變數 i 的記憶體位址而非數值 10。"
  },

  # Unit 2: Singly Linked Lists & Chain (4: 2E, 1M, 1H)
  {
    "q": 3, "score": 2, "ans": "ABDE",
    "text": "關於「單向鏈結串列 (Singly Linked Lists)」的結構與記憶體配置特性，下列敘述哪些是正確的？（多選題）",
    "opts": [
      "鏈結串列中的各個節點不需儲存在連續的記憶體位置中。",
      "每次重新執行程式時，各個節點所分配到的記憶體位址可能會改變。",
      "在鏈結表示法中，元素在邏輯上的先後順序必須與它們在記憶體位址上的高低順序完全一致。",
      "每個節點至少包含資料欄位 (Data Field) 與指向下一個節點的連結欄位 (Link Field)。",
      "若指標 <code>ptr</code> 指向串列的第一個節點，則可透過 <code>ptr→link</code> 存取第二個節點。"
    ],
    "exp": "正確為 ABDE。C 錯：循序陣列表示法元素順序才與記憶體順序一致，鏈結表示法節點可分散在記憶體任意位置，不需與邏輯順序一致。"
  },
  {
    "q": 4, "score": 2, "ans": "BC",
    "text": "假設要在一個非空單向鏈結串列中，將一個已知節點 <code>mat</code>（位於 <code>cat</code> 與 <code>sat</code> 之間，即 <code>bat → cat → mat → sat → vat → NULL</code>）刪除並釋放其記憶體，下列哪些敘述與操作是正確的？（多選題）",
    "opts": [
      "必須將 <code>sat</code> 與 <code>vat</code> 的資料往前搬移一格，才能填補 <code>mat</code> 留下的空缺。",
      "只需找到緊接在 <code>mat</code> 之前的節點 <code>cat</code>，並將 <code>cat→link</code> 指向 <code>mat→link</code>（即 <code>sat</code>）。",
      "在將 <code>cat→link</code> 改指向 <code>sat</code> 之後、呼叫 <code>free(mat)</code> 之前，雖然 <code>mat→link</code> 仍指向 <code>sat</code>，但 <code>mat</code> 已不在串列中。",
      "若沒有前驅節點 <code>cat</code> 的指標，僅憑指向 <code>mat</code> 的指標即可在 O(1) 時間內完成刪除。",
      "若被刪除的是串列的第一個節點 <code>bat</code>，則不需要修改指向串列開頭的頭指標 <code>ptr</code>。"
    ],
    "exp": "正確為 BC。A 錯：鏈結串列刪除不需搬移資料；D 錯：單向串列僅有 target 指標無法 O(1) 找到前驅節點；E 錯：刪除首節點時必須更新頭指標 *ptr = (*ptr)→link。"
  },
  {
    "q": 5, "score": 2, "ans": "ACD",
    "text": "關於反轉單向鏈結串列函數 <code>list_pointer invert(list_pointer lead)</code> 的運作機制與複雜度分析，下列哪些敘述正確？（多選題）",
    "opts": [
      "演算法需額外使用兩個指標變數（如 <code>middle</code> 與 <code>trail</code>）來協助反轉指標方向，不需配置新的節點空間。",
      "對於長度為 n（n ≥ 1）的單向鏈結串列，反轉的時間複雜度為 O(n<sup>2</sup>)。",
      "若輸入為空串列（<code>lead == NULL</code>），函數內的 <code>while</code> 迴圈不會執行，並直接回傳 <code>NULL</code>。",
      "若輸入串列僅有 1 個節點，函數執行完畢後仍回傳該節點指標，且其 <code>link</code> 欄位為 <code>NULL</code>。",
      "迴圈結束後，原本的串列頭指標 <code>lead</code> 會變為 <code>NULL</code>，而 <code>middle</code> 指向反轉後的新首節點。"
    ],
    "exp": "正確為 ACD（依原碼 return middle，E 亦成立；嚴格檢視：E 亦為真，迴圈終止條件為 while (lead) 結束即 lead == NULL，middle 為最後處理的節點即新首節點，故本題正確選項為 ACDE）。"
  },
  {
    "q": 6, "score": 2, "ans": "ABE",
    "text": "綜合比較「循序陣列表示法 (Sequential Representation)」與「單向鏈結串列 (Singly Linked List)」儲存有序串列的操作特性，下列哪些敘述正確？（多選題）",
    "opts": [
      "在陣列表示法中，於串列中間插入或刪除元素時，平均與最差情況下皆需搬移 O(n) 個元素。",
      "在單向鏈結串列中，若已知插入位置的前驅節點指標，插入新節點僅需 O(1) 時間。",
      "單向鏈結串列可以透過索引計算公式在 O(1) 時間內直接存取第 k 個節點。",
      "陣列表示法因為不需要儲存指標欄位，因此永遠不會有記憶體空間浪費的問題。",
      "單向鏈結串列每個節點皆需額外儲存指標 (link)，當資料項目本身很小（例如單一字元）時，指標所佔的空間比例會相對較高。"
    ],
    "exp": "正確為 ABE。C 錯：鏈結串列只能循序走訪存取第 k 個節點（O(k)）；D 錯：陣列預先配置固定大小，元素少時會浪費未用空間，元素多時則會溢位。"
  },

  # Unit 3: Dynamically Linked Stacks and Queues (3: 1E, 1M, 1H)
  {
    "q": 7, "score": 2, "ans": "ACD",
    "text": "關於「動態鏈結堆疊 (Linked Stack)」與「動態鏈結佇列 (Linked Queue)」的資料結構設計，下列哪些敘述正確？（多選題）",
    "opts": [
      "在動態鏈結堆疊中，節點的 <code>link</code> 方向是由堆疊頂端 (<code>top</code>) 指向堆疊底端，使得 Push 與 Pop 皆可在 <code>top</code> 端於 O(1) 時間完成。",
      "在動態鏈結佇列中，節點的 <code>link</code> 方向是由 <code>rear</code> 指向 <code>front</code>。",
      "在動態鏈結佇列中，節點的 <code>link</code> 方向是由 <code>front</code> 指向 <code>rear</code>，以便在 <code>front</code> 刪除、在 <code>rear</code> 加入。",
      "當同時存在多個堆疊與佇列時，動態鏈結實作可免除循序陣列實作中「某個結構空間不足而需搬移相鄰結構」的問題。",
      "若動態鏈結佇列只保留 <code>front</code> 指標而省略 <code>rear</code> 指標，則加入 (enqueue) 與刪除 (dequeue) 仍皆可在 O(1) 時間完成。"
    ],
    "exp": "正確為 ACD。B 錯：連結方向由 front 指向 rear；E 錯：若無 rear 指標，每次 enqueue 都必須從 front 走訪至尾端，耗時 O(n)。"
  },
  {
    "q": 8, "score": 2, "ans": "BCE",
    "text": "假設有一個初始為空的動態鏈結堆疊（<code>top = NULL</code>），依序執行 <code>add(&amp;top, 10)</code>、<code>add(&amp;top, 20)</code>、<code>add(&amp;top, 30)</code>，接著執行一次 <code>delete(&amp;top)</code>。下列關於此時堆疊狀態的敘述哪些正確？（多選題）",
    "opts": [
      "<code>delete(&amp;top)</code> 回傳的資料值為 <code>10</code>。",
      "<code>delete(&amp;top)</code> 回傳的資料值為 <code>30</code>。",
      "執行完 <code>delete(&amp;top)</code> 後，<code>top</code> 指向資料值為 <code>20</code> 的節點。",
      "資料值為 <code>10</code> 的節點其 <code>link</code> 欄位指向資料值為 <code>20</code> 的節點。",
      "資料值為 <code>20</code> 的節點其 <code>link</code> 欄位指向資料值為 <code>10</code> 的節點，且節點 <code>10</code> 的 <code>link</code> 為 <code>NULL</code>。"
    ],
    "exp": "正確為 BCE。Push 10, 20, 30 後，串列由 top 往下為 30 → 20 → 10 → NULL；Pop 一次彈出 top（30），剩下 20 → 10 → NULL。"
  },
  {
    "q": 9, "score": 2, "ans": "ABD",
    "text": "比較動態鏈結佇列的 <code>addq(&amp;front, &amp;rear, item)</code> 與 <code>deleteq(&amp;front)</code> 操作，下列哪些邊界條件與指標處理敘述正確？（多選題）",
    "opts": [
      "在 <code>addq</code> 中，當佇列原本為空（<code>*front == NULL</code>）時，必須同時將 <code>*front</code> 與 <code>*rear</code> 設為指向新節點 <code>temp</code>。",
      "在 <code>addq</code> 中，當佇列原本非空時，只需更新 <code>(*rear)→link = temp</code> 與 <code>*rear = temp</code>，不需更動 <code>*front</code>。",
      "在 <code>deleteq</code> 中，每次刪除前端節點時，都必須將 <code>*rear</code> 往後移動一個節點。",
      "若在 <code>deleteq</code> 中未檢查 <code>IS_EMPTY(*front)</code> 就直接執行 <code>temp = *front; item = temp→item;</code>，當佇列為空時會因對 <code>NULL</code> 指標解參考而發生執行期錯誤。",
      "動態鏈結佇列因為使用指標串接，即使系統記憶體已耗盡，<code>malloc</code> 也不會回傳 <code>NULL</code>。"
    ],
    "exp": "正確為 ABD。C 錯：一般情況下 deleteq 僅更新 *front = temp→link，不移動 rear；E 錯：系統記憶體耗盡時 malloc 仍會回傳 NULL。"
  },

  # Unit 4: Polynomials (3: 1E, 1M, 1H)
  {
    "q": 10, "score": 2, "ans": "ABCE",
    "text": "關於使用鏈結串列表示多項式 (Polynomials) 與多項式加法演算法 <code>padd(a, b)</code>，下列哪些敘述正確？（多選題）",
    "opts": [
      "在單向鏈結串列表示法中，每個節點通常包含係數 (coef)、指數 (expon) 與連結指標 (link)。",
      "多項式中的各項通常依照指數由高到低嚴格遞減排列。",
      "在 <code>padd(a, b)</code> 中，當 <code>a→expon == b→expon</code> 時，只有當 <code>a→coef + b→coef != 0</code> 才會建立新節點加入結果多項式。",
      "<code>padd(a, b)</code> 會直接修改輸入多項式 <code>a</code> 與 <code>b</code> 的原始節點來組成結果，不會配置任何新節點。",
      "若多項式 A 有 m 項、B 有 n 項，則 <code>padd(a, b)</code> 的時間複雜度為 O(m + n)。"
    ],
    "exp": "正確為 ABCE。D 錯：padd 透過 attach 呼叫 malloc 建立新的結果串列節點，不會破壞原本的 a 與 b。"
  },
  {
    "q": 11, "score": 2, "ans": "BCD",
    "text": "關於「環狀鏈結串列 (Circularly Linked Lists)」及其在多項式運算中的應用，下列哪些敘述正確？（多選題）",
    "opts": [
      "環狀鏈結串列中最後一個節點的 <code>link</code> 欄位為 <code>NULL</code>。",
      "環狀鏈結串列中最後一個節點的 <code>link</code> 欄位會指向串列的第一個節點。",
      "在每個多項式環狀串列中加入一個「標頭節點 (head node)」，可以讓零多項式與非零多項式採用一致的結構，無需撰寫額外的特例判斷。",
      "在帶標頭節點的環狀多項式中，標頭節點的 <code>coef</code> 欄位值對運算結果沒有影響。",
      "在 <code>cpadd(a, b)</code> 中，即使輸入的 <code>a</code> 與 <code>b</code> 皆為零多項式，演算法仍會因為 <code>starta == a</code> 條件成立而陷入無窮迴圈。"
    ],
    "exp": "正確為 BCD。A 錯：最後節點指向第一節點而非 NULL；E 錯：若 a 與 b 皆為零多項式，開始時 a 與 b 各自跳過標頭節點後又指回各自的標頭節點（expon 皆為 -1），進入 do-while 後 COMPARE(-1, -1) 為 0 且 starta == a 成立，立即設 done = TRUE 結束迴圈，不會無窮迴圈。"
  },
  {
    "q": 12, "score": 2, "ans": "AC",
    "text": "假設多項式 A(x) = 3x<sup>14</sup> + 2x<sup>8</sup> + 1 與 B(x) = 8x<sup>14</sup> − 2x<sup>8</sup> + 10x<sup>6</sup> 皆以「帶標頭節點的環狀鏈結串列」儲存，執行 <code>d = cpadd(a, b)</code>。下列關於結果多項式 <code>d</code> 的敘述哪些正確？（多選題）",
    "opts": [
      "結果串列 <code>d</code> 中包含 1 個標頭節點與 3 個有效項節點（<code>11x<sup>14</sup></code>、<code>10x<sup>6</sup></code>、<code>1x<sup>0</sup></code>），共 4 個節點。",
      "結果串列 <code>d</code> 中會包含一個係數為 <code>0</code>、指數為 <code>8</code> 的節點。",
      "在執行 <code>cpadd(a, b)</code> 的過程中，<code>x<sup>8</sup></code> 這一項因係數相加為 <code>0</code>，不會呼叫 <code>attach</code> 建立節點。",
      "結果串列 <code>d</code> 最後一個有效項 <code>1x<sup>0</sup></code> 的 <code>link</code> 欄位為 <code>NULL</code>。",
      "執行完 <code>cpadd(a, b)</code> 後，原本多項式 <code>a</code> 與 <code>b</code> 的節點會被自動歸還至 <code>avail</code> 串列。"
    ],
    "exp": "正確為 AC。B 錯：2 + (-2) = 0，if (sum) 為假故不建立該節點；D 錯：d 為環狀串列，最後節點指向標頭節點 d；E 錯：cpadd 保留原多項式 a 與 b，不會釋放它們。"
  },

  # Unit 5: Available List (2: 1E, 1M)
  {
    "q": 13, "score": 2, "ans": "ABD",
    "text": "關於「可用空間串列 (Available List, <code>avail</code>)」與 <code>get_node</code>、<code>ret_node</code>、<code>cerase</code> 的協同運作，下列哪些敘述正確？（多選題）",
    "opts": [
      "<code>avail</code> 串列將所有已釋放的節點串接成一條以 <code>NULL</code> 結尾的單向 chain。",
      "使用 <code>get_node</code> 與 <code>ret_node</code> 可以重複利用已釋放的節點，減少系統呼叫 <code>malloc</code> 與 <code>free</code> 的額外負擔。",
      "若程式改用 <code>avail</code> 串列管理節點，則某些地方仍可直接呼叫系統的 <code>free()</code> 釋放節點，不會影響 <code>avail</code> 串列的完整性。",
      "搭配 <code>avail</code> 串列，清除一個具有 n 個節點的環狀鏈結串列 <code>cerase(&amp;ptr)</code> 僅需固定次數的指標操作，時間複雜度為 O(1)。",
      "若不使用 <code>avail</code> 串列而直接逐節點呼叫 <code>free()</code> 來清除一條具有 n 個節點的單向鏈結串列（如 <code>erase</code>），時間複雜度為 O(1)。"
    ],
    "exp": "正確為 ABD。C 錯：若對仍在 avail 串列中的節點呼叫 system free() 會破壞 avail 串列；E 錯：逐節點 free() 必須走訪全部 n 個節點，時間複雜度為 O(n)。"
  },
  {
    "q": 14, "score": 2, "ans": "CE",
    "text": "假設初始狀態 <code>avail == NULL</code>。程式先後呼叫 4 次 <code>get_node()</code> 取得節點 P1、P2、P3、P4，接著依序執行 <code>ret_node(P2)</code>、<code>ret_node(P4)</code>，最後再呼叫 1 次 <code>get_node()</code> 並指派給指標 Q。下列敘述哪些正確？（多選題）",
    "opts": [
      "在取得 P1 至 P4 的過程中，系統共呼叫了 1 次 <code>malloc</code> 配置一塊包含 4 個節點的連續陣列。",
      "執行完兩次 <code>ret_node</code> 後，<code>avail</code> 串列依序為 <code>P2 → P4 → NULL</code>。",
      "執行完兩次 <code>ret_node</code> 後，<code>avail</code> 串列依序為 <code>P4 → P2 → NULL</code>。",
      "最後一次呼叫 <code>get_node()</code> 時，會再次呼叫 <code>malloc</code> 配置新節點給 Q。",
      "最後一次呼叫 <code>get_node()</code> 時，Q 會取得節點 <code>P4</code>，且 <code>avail</code> 變為指向 <code>P2</code>。"
    ],
    "exp": "正確為 CE。ret_node 採前端插入（LIFO 順序），故先放 P2 再放 P4 後，avail 為 P4 → P2 → NULL；接著 get_node() 從前端取出 P4 給 Q，avail 改指向 P2，不需呼叫 malloc。"
  },

  # Unit 6: Sparse Matrices Linked Representation (2: 1E, 1H)
  {
    "q": 15, "score": 2, "ans": "ABDE",
    "text": "關於稀疏矩陣 (Sparse Matrix) 的「鏈結表示法 (Linked Representation)」，下列哪些敘述正確？（多選題）",
    "opts": [
      "矩陣中的每一個非零元素皆以一個 <code>entry node</code> 表示，包含 <code>row</code>、<code>col</code>、<code>value</code> 以及 <code>down</code>、<code>right</code> 指標。",
      "每一個列 (row) 與每一個行 (column) 各自形成一個帶有標頭節點 (head node) 的環狀鏈結串列。",
      "一個 3 × 5 的稀疏矩陣，總共需要配置 8 個標頭節點（3 個列標頭 + 5 個行標頭）以及 1 個主標頭節點。",
      "所有列／行的標頭節點會透過 <code>u.next</code> 欄位與儲存矩陣維度的主標頭節點串接成一個環狀串列。",
      "使用 <code>union</code> 讓 <code>head node</code> 的 <code>next</code> 指標與 <code>entry node</code> 的 <code>(row, col, value)</code> 共用記憶體空間，可以有效節省每個節點的空間開銷。"
    ],
    "exp": "正確為 ABDE。C 錯：第 i 個 head node 同時共用為第 i 列與第 i 行的標頭節點，故 3 × 5 矩陣只需 max(3, 5) = 5 個共用標頭節點加上 1 個主標頭節點，共 6 個。"
  },
  {
    "q": 16, "score": 2, "ans": "BC",
    "text": "追蹤鏈結稀疏矩陣釋放函數 <code>void merase(matrix_pointer *node)</code>：<pre>matrix_pointer x, y, head = (*node)→right;\nfor (i = 0; i &lt; (*node)→u.entry.row; i++) {\n  y = head→right;\n  while (y != head) { x = y; y = y→right; free(x); }\n  x = head; head = head→u.next; free(x);\n}\ny = head;\nwhile (y != *node) { x = y; y = y→u.next; free(x); }\nfree(*node); *node = NULL;</pre>若矩陣有 3 列、5 行（即 <code>num_heads = 5</code>，標頭節點為 <code>hdnode[0..4]</code>），下列關於此釋放過程的敘述哪些正確？（多選題）",
    "opts": [
      "第一個 <code>for</code> 迴圈就已經釋放了全部 5 個列／行標頭節點 <code>hdnode[0..4]</code>。",
      "第一個 <code>for</code> 迴圈逐列釋放了所有非零 <code>entry node</code> 以及前 3 個標頭節點 <code>hdnode[0..2]</code>。",
      "第二個 <code>while (y != *node)</code> 迴圈是用來釋放剩餘未釋放的 <code>hdnode[3]</code> 與 <code>hdnode[4]</code>（當行數大於列數時）。",
      "在釋放過程中，演算法同時沿著 <code>down</code> 指標走訪並再次釋放每個 <code>entry node</code>。",
      "若改用 <code>avail</code> 串列與類似 <code>cerase</code> 的技巧，每一列的環狀串列其實可以在 O(1) 時間內整體歸還。"
    ],
    "exp": "正確為 BCE（E 亦為教材第 33 頁投影片提出之 Alternative 思考重點，故 BCE 皆正確）。"
  },

  # Unit 7: Equivalence Relations (2: 1M, 1H)
  {
    "q": 17, "score": 2, "ans": "ACD",
    "text": "在尋找等價類 (Equivalence Classes) 的程式設計中（假設共有 n 個元素，編號 <code>0</code> 至 <code>n − 1</code>），下列哪些敘述正確？（多選題）",
    "opts": [
      "在 Phase 1 讀入配對 <code>&lt;i, j&gt;</code> 時，若讀入 <code>m</code> 組配對，總共會配置 <code>2m</code> 個鏈結串列節點。",
      "在 Phase 1 中，必須先檢查 <code>j</code> 是否已存在於 <code>seq[i]</code> 中，若已存在則不可插入，否則 Phase 2 會陷入無窮迴圈。",
      "在 Phase 2 中，利用陣列 <code>out[0..n-1]</code> 標記元素是否已輸出，確保每個元素最多只會被輸出一次與入堆疊一次。",
      "Phase 2 尋找同一個等價類的過程，本質上是利用堆疊進行深度優先搜尋 (DFS) 走訪連通分量。",
      "若共有 n 個元素與 m 組配對，整個兩階段演算法的時間複雜度為 O(n × m)。"
    ],
    "exp": "正確為 ACD。B 錯：即使輸入重複配對，Phase 2 透過 out[j] 判斷是否已拜訪過，不會陷入無窮迴圈；E 錯：每個節點與元素最多被處理常數次，總時間複雜度為 O(m + n)。"
  },
  {
    "q": 18, "score": 2, "ans": "BCE",
    "text": "已知有 12 個多邊形編號 <code>0</code> 至 <code>11</code>，等價配對依序為：<code>0 ≡ 4</code>、<code>3 ≡ 1</code>、<code>6 ≡ 10</code>、<code>8 ≡ 9</code>、<code>7 ≡ 4</code>、<code>6 ≡ 8</code>、<code>3 ≡ 5</code>、<code>2 ≡ 11</code>、<code>11 ≡ 0</code>。執行教材的兩階段等價類程式時，下列敘述哪些正確？（多選題）",
    "opts": [
      "這 12 個元素最終會被劃分為 4 個彼此互斥的等價類。",
      "這 12 個元素最終會被劃分為 3 個彼此互斥的等價類：<code>{0, 2, 4, 7, 11}</code>、<code>{1, 3, 5}</code> 與 <code>{6, 8, 9, 10}</code>。",
      "在 Phase 2 從 <code>i = 0</code> 開始輸出第一個等價類時，因 <code>seq[0]</code> 前端為 <code>11</code>、後端為 <code>4</code>，輸出的第一個元素為 <code>0</code>，緊接著依序輸出 <code>11</code> 與 <code>4</code>。",
      "在 Phase 2 處理完 <code>0</code> 的等價類後，下一個啟動新等價類的起始索引為 <code>i = 2</code>。",
      "在 Phase 2 中，當 <code>i = 4</code> 時，因為 <code>out[4]</code> 已經被設為 <code>FALSE</code>，所以不會重複輸出新的等價類。"
    ],
    "exp": "正確為 BCE。A 錯：共 3 個等價類；D 錯：0 的等價類包含 {0, 2, 4, 7, 11}，因此 i = 1 尚未輸出（out[1] == TRUE），下一個起始索引為 i = 1。"
  },

  # Unit 8: Doubly Linked Lists (2: 1M, 1H)
  {
    "q": 19, "score": 2, "ans": "ABDE",
    "text": "關於「帶有標頭節點的雙向環狀鏈結串列 (Doubly Linked Circular List with Head Node)」，下列哪些敘述正確？（多選題）",
    "opts": [
      "標頭節點的存在可以消除「空串列」或「刪除第一個／最後一個資料節點」時的特殊指標處理情況。",
      "從串列中任一節點出發，皆可沿著 <code>rlink</code> 順向走訪或沿著 <code>llink</code> 逆向走訪整個串列。",
      "在雙向環狀串列中，最後一個資料節點的 <code>rlink</code> 為 <code>NULL</code>，而標頭節點的 <code>llink</code> 為 <code>NULL</code>。",
      "執行 <code>dinsert(node, newnode)</code> 時，會將 <code>newnode</code> 插入到 <code>node</code> 的右側，過程中需修改 4 個指標欄位。",
      "執行 <code>ddelete(node, deleted)</code> 時，若 <code>node == deleted</code>（嘗試刪除標頭節點），函數應拒絕刪除並發出錯誤提示。"
    ],
    "exp": "正確為 ABDE。C 錯：雙向環狀串列沒有 NULL 指標，最後節點的 rlink 指向標頭節點，標頭節點的 llink 指向最後節點。"
  },
  {
    "q": 20, "score": 2, "ans": "ACD",
    "text": "假設有一個帶標頭節點 <code>head</code> 的雙向環狀鏈結串列，目前包含兩個資料節點 <code>A</code> 與 <code>B</code>，其順向連結順序為 <code>head ⇄ A ⇄ B ⇄ head</code>。若依序執行 <code>dinsert(A, C)</code> 與 <code>ddelete(head, A)</code>，則操作完成後串列的指標狀態下列哪些正確？（多選題）",
    "opts": [
      "<code>head→rlink</code> 指向節點 <code>C</code>。",
      "<code>head→rlink</code> 指向節點 <code>B</code>。",
      "<code>C→llink</code> 指向 <code>head</code>，且 <code>C→rlink</code> 指向 <code>B</code>。",
      "<code>B→llink</code> 指向 <code>C</code>，且 <code>B→rlink</code> 指向 <code>head</code>。",
      "節點 <code>A</code> 雖然已被 <code>free</code>，但 <code>C→llink</code> 仍指向 <code>A</code>。"
    ],
    "exp": "正確為 ACD。dinsert(A, C) 將 C 插入 A 右側，串列變為 head ⇄ A ⇄ C ⇄ B ⇄ head；接著 ddelete(head, A) 刪除 A，使 head→rlink = C 且 C→llink = head，最終串列為 head ⇄ C ⇄ B ⇄ head。"
  }
]

essay_questions = [
  # Unit 1: Pointers & Dynamic Memory (3: 1E, 1M, 1H)
  {
    "q": 1, "score": 5,
    "title": "（5%）指標運算子與動態記憶體配置基礎",
    "prompt": "在 C 語言程式設計中，指標 (Pointers) 提供了高度的彈性與效率，但若使用不當也容易造成嚴重錯誤。請回答下列問題：<br>1. 請說明運算子 <code>&amp;</code> 與 <code>*</code> 在指標操作上的定義與差異，並寫出宣告一個整數變數 <code>x</code> 與整數指標 <code>px</code>、令 <code>px</code> 指向 <code>x</code>、再透過 <code>px</code> 將 <code>x</code> 設為 <code>50</code> 的完整 C 敘述。<br>2. 請說明使用 <code>malloc</code> 與 <code>free</code> 進行動態記憶體管理時，為何建議「指標未指向任何物件時應設為 <code>NULL</code>」以及「進行跨型別指標轉換時應使用明確型別轉型 (explicit type cast)」？"
  },
  {
    "q": 2, "score": 5,
    "title": "（5%）動態記憶體配置程式碼追蹤與錯誤診斷",
    "prompt": "觀察以下 C 語言程式片段：<pre>int *p1, *p2;\np1 = (int *) malloc(sizeof(int));\n*p1 = 100;\np2 = p1;\nfree(p1);\np1 = NULL;\nprintf(\"%d\\n\", *p2);</pre>請回答下列問題：<br>1. 執行完 <code>p2 = p1;</code> 後，<code>p1</code> 與 <code>p2</code> 各自指向何處？共配置了幾塊 <code>sizeof(int)</code> 的堆積區 (heap) 空間？<br>2. 執行 <code>free(p1); p1 = NULL;</code> 後，最後一行的 <code>printf(\"%d\\n\", *p2);</code> 會引發什麼問題（請以資料結構與記憶體管理術語說明）？應如何修改以確保安全？"
  },
  {
    "q": 3, "score": 5,
    "title": "（5%）有序串列的循序陣列表示法與鏈結表示法比較",
    "prompt": "假設有一個依字母順序排列的三字母英文單字有序串列 <code>(bat, cat, sat, vat)</code>。請比較「一維陣列循序表示法 (Sequential Representation)」與「指標鏈結表示法 (Linked Representation)」在以下三個面向的差異與時間複雜度（假設串列長度為 n）：<br>1. 記憶體配置方式與元素邏輯順序的關係。<br>2. 在 <code>cat</code> 與 <code>sat</code> 之間插入新單字 <code>mat</code> 的操作步驟與時間複雜度。<br>3. 從串列中刪除單字 <code>cat</code> 的操作步驟與時間複雜度。"
  },

  # Unit 2: Singly Linked Lists & Chain (5: 2E, 2M, 1H)
  {
    "q": 4, "score": 5,
    "title": "（5%）單向鏈結串列的節點結構宣告與雙節點建立追蹤",
    "prompt": "請使用 C 語言的自我參考結構 (Self-Referential Structure)，寫出儲存整數資料的單向鏈結串列節點 <code>list_node</code> 與指標型別 <code>list_pointer</code> 的 <code>typedef</code> 宣告；並撰寫一個函數 <code>list_pointer create2(void)</code>，動態配置兩個節點（資料依序為 <code>10</code> 與 <code>20</code>，第二個節點指向 <code>NULL</code>），回傳指向第一個節點的指標（需包含 <code>IS_FULL</code> 記憶體不足檢查）。"
  },
  {
    "q": 5, "score": 5,
    "title": "（5%）單向鏈結串列的插入操作與指標順序分析",
    "prompt": "假設有一個非空單向鏈結串列 <code>*ptr</code>，已知指標 <code>node</code> 指向串列中的某一個節點，而 <code>temp</code> 指向一個剛配置好且 <code>temp→data = 50</code> 的新節點。<br>1. 請寫出將 <code>temp</code> 插入到 <code>node</code> 之後的兩行核心指標賦值程式碼。<br>2. 若將這兩行程式碼的順序顛倒執行，請畫出（以文字箭頭圖表示）指標錯誤連接後的串列狀態，並說明會造成什麼後果。<br>3. 若原串列為空串列（<code>*ptr == NULL</code>），應如何處理新節點 <code>temp</code> 的插入？"
  },
  {
    "q": 6, "score": 5,
    "title": "（5%）單向鏈結串列的刪除函數實作與邊界條件",
    "prompt": "請撰寫 C 函數 <code>void delete(list_pointer *ptr, list_pointer trail, list_pointer node)</code>，從頭指標為 <code>*ptr</code> 的單向鏈結串列中刪除節點 <code>node</code>（其中 <code>trail</code> 為 <code>node</code> 的前驅節點），並釋放 <code>node</code> 的記憶體。請在解答中明確說明並處理以下兩種情況：<br>1. <code>node</code> 為串列的第一個節點（<code>trail == NULL</code>）。<br>2. <code>node</code> 為串列的中間或最後一個節點（<code>trail != NULL</code>）。"
  },
  {
    "q": 7, "score": 5,
    "title": "（5%）追蹤反轉單向鏈結串列演算法 (Invert Chain)",
    "prompt": "給定以下反轉單向鏈結串列的 C 函數：<pre>list_pointer invert(list_pointer lead) {\n  list_pointer middle, trail;\n  middle = NULL;\n  while (lead) {\n    trail = middle;\n    middle = lead;\n    lead = lead→link;\n    middle→link = trail;\n  }\n  return middle;\n}</pre>假設輸入串列為 <code>A → B → C → NULL</code>（初始 <code>lead</code> 指向 <code>A</code>）。請逐步追蹤 <code>while</code> 迴圈的每一次疊代（第 1 次、第 2 次、第 3 次結束時），列出 <code>lead</code>、<code>middle</code>、<code>trail</code> 的指向以及各節點 <code>A</code>、<code>B</code>、<code>C</code> 的 <code>link</code> 欄位指向，並說明該演算法的時間與額外空間複雜度。"
  },
  {
    "q": 8, "score": 5,
    "title": "（5%）單向鏈結串列串接函數 (Concatenate) 與特殊情境分析",
    "prompt": "請撰寫 C 函數 <code>list_pointer concatenate(list_pointer ptr1, list_pointer ptr2)</code>，將單向鏈結串列 <code>ptr2</code> 串接到 <code>ptr1</code> 的尾端並回傳結果串列的頭指標（不可配置新節點）。接著請分析：<br>1. 當 <code>ptr1</code> 為空串列（<code>NULL</code>）而 <code>ptr2</code> 非空時的執行路徑與回傳值。<br>2. 若 <code>ptr1</code> 與 <code>ptr2</code> 皆非空，且呼叫端誤將同一條串列傳入兩參數，即執行 <code>ptr1 = concatenate(ptr1, ptr1);</code>，此時串列結構會變成什麼形態？若後續對該結果呼叫 <code>print_list(ptr1)</code> 會發生什麼事？"
  },

  # Unit 3: Dynamically Linked Stacks and Queues (4: 1E, 1M, 2H)
  {
    "q": 9, "score": 5,
    "title": "（5%）動態鏈結堆疊的 Push 與 Pop 實作",
    "prompt": "假設堆疊節點結構定義為 <code>typedef struct stack *stack_pointer; typedef struct stack { element item; stack_pointer link; };</code>。請以 C 語言撰寫動態鏈結堆疊的加入函數 <code>void add(stack_pointer *top, element item)</code> 與刪除函數 <code>element delete(stack_pointer *top)</code>，並說明這兩個操作的時間複雜度為何皆為 O(1)。"
  },
  {
    "q": 10, "score": 5,
    "title": "（5%）動態鏈結佇列的 Enqueue 與 Dequeue 實作與指標方向設計",
    "prompt": "在動態鏈結佇列中，為何節點的 <code>link</code> 指標方向必須設計為「由 <code>front</code> 指向 <code>rear</code>」，而不是「由 <code>rear</code> 指向 <code>front</code>」？請結合 <code>addq(queue_pointer *front, queue_pointer *rear, element item)</code> 與 <code>deleteq(queue_pointer *front)</code> 的指標更新步驟與時間複雜度進行完整論證。"
  },
  {
    "q": 11, "score": 5,
    "title": "（5%）同時管理多個動態鏈結堆疊與佇列的資料結構設計",
    "prompt": "當系統需要同時維護 <code>MAX_STACKS</code>（例如 10）個堆疊與 <code>MAX_QUEUES</code>（例如 10）個佇列時：<br>1. 請寫出管理這 10 個堆疊與 10 個佇列所需的全域指標陣列宣告與初始化方式。<br>2. 若要對第 <code>i</code> 個佇列加入元素 <code>item</code>，應如何傳遞參數呼叫 <code>addq</code>？<br>3. 說明此設計相較於「將多個堆疊／佇列共享同一個一維陣列」在空間與時間效率上的主要優勢。"
  },
  {
    "q": 12, "score": 5,
    "title": "（5%）以環狀鏈結串列實作單一指標佇列之設計分析",
    "prompt": "標準的單向鏈結佇列需要同時維護 <code>front</code> 與 <code>rear</code> 兩個外部指標。若改用「不帶標頭節點的環狀鏈結串列 (Circularly Linked List)」來實作佇列，並只使用「一個」外部指標 <code>rear</code> 指向佇列的最後一個節點：<br>1. 請問佇列的第一個元素（<code>front</code> 位置）該如何透過 <code>rear</code> 存取？<br>2. 請寫出在此結構下進行 <code>enqueue</code>（加入尾端）與 <code>dequeue</code>（刪除前端，需考慮空佇列與僅剩 1 個節點的邊界情況）的指標操作步驟，並說明兩者的時間複雜度。"
  },

  # Unit 4: Polynomials (5: 2E, 2M, 1H)
  {
    "q": 13, "score": 5,
    "title": "（5%）單向鏈結串列表示多項式與 attach 輔助函數實作",
    "prompt": "假設多項式節點定義為 <code>typedef struct poly_node *poly_pointer; typedef struct poly_node { int coef; int expon; poly_pointer link; };</code>。<br>1. 請畫出多項式 A(x) = 3x<sup>14</sup> + 2x<sup>8</sup> + 1 與 B(x) = 8x<sup>14</sup> − 3x<sup>10</sup> + 10x<sup>6</sup> 的單向鏈結串列節點圖示（標明各節點的 <code>coef</code>、<code>expon</code> 與 <code>NULL</code> 結尾）。<br>2. 請撰寫輔助函數 <code>void attach(float coefficient, int exponent, poly_pointer *ptr)</code>，建立新節點並接在 <code>*ptr</code> 所指節點之後，同時更新 <code>*ptr</code> 指向該新節點。"
  },
  {
    "q": 14, "score": 5,
    "title": "（5%）多項式加法演算法 (padd) 步驟追蹤與複雜度推導",
    "prompt": "已知多項式 A(x) = 3x<sup>14</sup> + 2x<sup>8</sup> + 1（m = 3 項）與 B(x) = 8x<sup>14</sup> − 3x<sup>10</sup> + 10x<sup>6</sup> − 1（n = 4 項），使用單向鏈結串列加法 <code>padd(a, b)</code> 計算 A(x) + B(x)。<br>1. 請依序寫出每次呼叫 <code>COMPARE(a→expon, b→expon)</code> 的比較結果（-1、0 或 1）以及結果串列的節點建立過程。<br>2. 請推導一般情況下（A 有 m 項、B 有 n 項），<code>padd(a, b)</code> 在最差情況下的「係數加法次數」、「指數比較次數」與「新節點建立數」，並給出總時間複雜度。"
  },
  {
    "q": 15, "score": 5,
    "title": "（5%）帶標頭節點之環狀鏈結串列多項式表示法與優勢分析",
    "prompt": "在將多項式改以環狀鏈結串列表示時，為何會在每個多項式串列中額外加入一個「標頭節點 (head node)」？請回答下列問題：<br>1. 畫出「零多項式 (Zero polynomial)」與「A(x) = 3x<sup>14</sup> + 2x<sup>8</sup> + 1」在帶標頭節點之環狀鏈結串列中的結構圖示。<br>2. 說明標頭節點的 <code>coef</code> 與 <code>expon</code> 欄位在 <code>cpadd(a, b)</code> 中如何設計與運作，以及加入標頭節點後對 <code>cerase</code> 函數有何簡化效果。"
  },
  {
    "q": 16, "score": 5,
    "title": "（5%）追蹤帶標頭節點之環狀多項式加法 (cpadd)",
    "prompt": "觀察以下 <code>cpadd</code> 片段（<code>a</code>、<code>b</code> 為帶標頭節點之環狀多項式，標頭節點 <code>expon = -1</code>）：<pre>starta = a; a = a→link; b = b→link;\nd = get_node(); d→expon = -1; lastd = d;\ndo {\n  switch (COMPARE(a→expon, b→expon)) {\n    case -1: attach(b→coef, b→expon, &amp;lastd); b = b→link; break;\n    case  0: if (starta == a) done = TRUE;\n             else { sum = a→coef + b→coef;\n                    if (sum) attach(sum, a→expon, &amp;lastd);\n                    a = a→link; b = b→link; }\n             break;\n    case  1: attach(a→coef, a→expon, &amp;lastd); a = a→link; break;\n  }\n} while (!done);\nlastd→link = d;</pre>假設 A(x) = 5x<sup>2</sup>（1 個有效項）且 B(x) 為「零多項式」（0 個有效項）。請逐步追蹤 <code>do-while</code> 迴圈的每一次執行（包含變數 <code>a→expon</code>、<code>b→expon</code>、<code>COMPARE</code> 回傳值、執行的分支與 <code>done</code> 狀態），說明最終回傳的串列結構為何。"
  },
  {
    "q": 17, "score": 5,
    "title": "（5%）環狀鏈結串列的前端與尾端 O(1) 插入操作",
    "prompt": "在一個不帶標頭節點的環狀鏈結串列中，若將串列外部指標 <code>ptr</code> 指向串列的「最後一個節點」（若為空串列則 <code>*ptr == NULL</code>）：<br>1. 請撰寫 C 函數 <code>void insert_front(list_pointer *ptr, list_pointer node)</code>，將新節點 <code>node</code> 插入串列的最前端（需處理空串列與非空串列兩種情況）。<br>2. 若要改為將 <code>node</code> 插入串列的「最尾端」（<code>insert_rear</code>），只需在 <code>insert_front</code> 的 <code>else</code> 區塊中增加哪一行敘述即可？請說明原因。"
  },

  # Unit 5: Available List (2: 1E, 1H)
  {
    "q": 18, "score": 5,
    "title": "（5%）可用空間串列 (Available List) 的 get_node 與 ret_node 實作",
    "prompt": "為了避免頻繁呼叫系統的 <code>malloc</code> 與 <code>free</code>，我們可以自行維護一條以全域指標 <code>avail</code>（初始為 <code>NULL</code>）為首的可用空間串列 (Available List)。請撰寫 C 函數 <code>poly_pointer get_node(void)</code> 與 <code>void ret_node(poly_pointer ptr)</code>，並說明這兩個操作的時間複雜度。"
  },
  {
    "q": 19, "score": 5,
    "title": "（5%）環狀鏈結串列的 O(1) 清除演算法 (cerase) 指標追蹤",
    "prompt": "給定以下清除環狀鏈結串列的 C 函數：<pre>void cerase(poly_pointer *ptr) {\n  poly_pointer temp;\n  if (*ptr) {\n    temp = (*ptr)→link;\n    (*ptr)→link = avail;\n    avail = temp;\n    *ptr = NULL;\n  }\n}</pre>1. 請逐步說明這四行指標賦值如何將一條具有 n 個節點的環狀鏈結串列整條併入 <code>avail</code> 串列前端，並證明其時間複雜度為何為 O(1)（與節點數 n 無關）。<br>2. 若改為清除一條「非環狀的單向鏈結串列 (Chain)」，能否在不走訪整條串列的情況下於 O(1) 時間內將整條串列併入 <code>avail</code> 串列前端（假設只有頭指標 <code>*ptr</code>，沒有尾指標）？請說明理由。"
  },

  # Unit 6: Sparse Matrices Linked Representation (4: 1E, 2M, 1H)
  {
    "q": 20, "score": 5,
    "title": "（5%）鏈結稀疏矩陣的結構圖示與節點數計算",
    "prompt": "考慮一個 4 × 4 的稀疏矩陣，其中僅有 5 個非零元素：<code>a<sub>0,2</sub> = 11</code>、<code>a<sub>1,0</sub> = 12</code>、<code>a<sub>1,1</sub> = 5</code>、<code>a<sub>2,1</sub> = -4</code>、<code>a<sub>3,3</sub> = -15</code>。<br>1. 若採用教材的「環狀鏈結稀疏矩陣表示法」，總共需要配置多少個 <code>head node</code>（含主標頭節點）與多少個 <code>entry node</code>？<br>2. 請以文字與箭頭結構清楚描述第 1 列（Row 1）的環狀鏈結串列與第 1 行（Column 1）的環狀鏈結串列各自包含哪些節點，以及各節點的 <code>right</code> 與 <code>down</code> 指標分別指向何處。"
  },
  {
    "q": 21, "score": 5,
    "title": "（5%）鏈結稀疏矩陣中 union 結構設計原理分析",
    "prompt": "在教材的稀疏矩陣節點定義 <code>struct matrix_node</code> 中，使用了 <code>tagfield tag</code>（值為 <code>head</code> 或 <code>entry</code>）搭配 <code>union { matrix_pointer next; entry_node entry; } u;</code>。請說明：<br>1. 為何 <code>head node</code> 與 <code>entry node</code> 要設計成同一個 <code>struct matrix_node</code> 型別，而不是兩個完全獨立的結構？<br>2. <code>union</code> 成員 <code>u</code> 在 <code>tag == head</code> 與 <code>tag == entry</code> 時分別存放什麼資料？這樣的設計在記憶體使用上有何好處？"
  },
  {
    "q": 22, "score": 5,
    "title": "（5%）追蹤 mread 建立鏈結稀疏矩陣的過程",
    "prompt": "在鏈結稀疏矩陣的讀取函數 <code>mread(void)</code> 中，程式假設輸入的非零項是依照列優先 (row-major) 順序提供。請說明 <code>mread</code> 如何利用以下變數與指標在 O(max(num_rows, num_cols) + num_terms) 時間內完成整張網狀環狀串列的建構：<br>1. 變數 <code>current_row</code> 與指標 <code>last</code> 如何協助建構並封閉每一列的環狀串列？<br>2. 陣列 <code>hdnode[col]→u.next</code> 在讀入非零項的迴圈期間扮演什麼臨時角色？全部項目讀完後又如何轉換為最終的標頭節點環狀串列？"
  },
  {
    "q": 23, "score": 5,
    "title": "（5%）稀疏矩陣釋放函數 merase 的時間複雜度與 O(1) 單列釋放改進",
    "prompt": "標準的 <code>merase(matrix_pointer *node)</code> 函數需逐列走訪每個非零項目並呼叫 <code>free()</code>，其時間複雜度為 O(num_rows + num_cols + num_terms)。<br>1. 請解釋為何當 <code>num_cols &gt; num_rows</code> 時，<code>merase</code> 在釋放完所有列之後，還需要額外執行一個迴圈 <code>while (y != *node)</code>？<br>2. 若改為搭配可用空間串列 <code>avail</code>，請寫出如何利用「每一列本身已是帶標頭節點之環狀鏈結串列」的特性，在 O(1) 時間內將單一列（假設標頭節點為 <code>head</code>）的所有 <code>entry node</code> 與該 <code>head</code> 節點一併歸還給 <code>avail</code> 串列（提示：注意 <code>head</code> 的同列連結是 <code>right</code> 而非 <code>link</code>）。"
  },

  # Unit 7: Equivalence Relations (3: 1E, 1M, 1H)
  {
    "q": 24, "score": 5,
    "title": "（5%）等價關係定義與兩階段等價類演算法之 Phase 1 追蹤",
    "prompt": "1. 請寫出數學上「等價關係 (Equivalence Relation)」的三個定義性質。<br>2. 假設有 8 個多邊形（編號 <code>0</code> 至 <code>7</code>），初始 <code>seq[0..7] = NULL</code>。在 Phase 1 依序讀入以下等價配對：<code>0 ≡ 4</code>、<code>3 ≡ 1</code>、<code>7 ≡ 4</code>、<code>3 ≡ 5</code>、<code>2 ≡ 0</code>（每次皆插入串列最前端）。請畫出 Phase 1 執行完畢後，陣列 <code>seq[0]</code> 至 <code>seq[7]</code> 各個鏈結串列的完整狀態。"
  },
  {
    "q": 25, "score": 5,
    "title": "（5%）追蹤等價類演算法之 Phase 2 堆疊運作過程",
    "prompt": "承接等價類演算法的 Phase 2 程式碼片段：<pre>for (i = 0; i &lt; n; i++)\n  if (out[i]) {\n    printf(\"\\nNew class: %5d\", i);\n    out[i] = FALSE;\n    x = seq[i]; top = NULL;\n    for (;;) {\n      while (x) {\n        j = x→data;\n        if (out[j]) {\n          printf(\"%5d\", j); out[j] = FALSE;\n          y = x→link; x→link = top; top = x; x = y;\n        } else x = x→link;\n      }\n      if (!top) break;\n      x = seq[top→data]; top = top→link;\n    }\n  }</pre>假設 <code>n = 6</code>，且 Phase 1 結束後的串列為：<code>seq[0]: 2 → 4 → NULL</code>、<code>seq[1]: 3 → NULL</code>、<code>seq[2]: 0 → NULL</code>、<code>seq[3]: 5 → 1 → NULL</code>、<code>seq[4]: 0 → NULL</code>、<code>seq[5]: 3 → NULL</code>。請逐步追蹤 <code>i = 0</code> 進入 <code>if (out[0])</code> 後，第一個等價類的輸出順序以及堆疊 <code>top</code> 的推入 (push) 與彈出 (pop) 變化。"
  },
  {
    "q": 26, "score": 5,
    "title": "（5%）等價類演算法的時空複雜度與原地堆疊技巧分析",
    "prompt": "假設輸入包含 <code>n</code> 個元素（編號 <code>0</code> 至 <code>n − 1</code>）與 <code>m</code> 組等價配對。請分析教材中兩階段尋找等價類演算法的：<br>1. Phase 1 的時間複雜度與空間複雜度（以 <code>m</code> 與 <code>n</code> 表示）。<br>2. Phase 2 的時間複雜度，並解釋為何內層看似有多層巢狀迴圈（<code>for</code>、<code>for(;;)</code>、<code>while(x)</code>），總時間複雜度卻仍為線性而非 O(n × m)？<br>3. 說明 Phase 2 如何在不呼叫 <code>malloc</code> 的情況下實作堆疊 <code>top</code>。"
  },

  # Unit 8: Doubly Linked Lists (4: 1E, 2M, 1H -> adjust to 5: 2E, 2M, 1H to total 30 essays!)
  {
    "q": 27, "score": 5,
    "title": "（5%）雙向鏈結串列結構宣告與雙向指標恆等式",
    "prompt": "1. 請寫出雙向鏈結串列節點 <code>node</code> 與指標型別 <code>node_pointer</code> 的 C 語言 <code>typedef</code> 宣告（包含 <code>llink</code>、<code>item</code>、<code>rlink</code>）。<br>2. 請畫出「帶有標頭節點的空雙向環狀鏈結串列」與「包含兩個資料節點 A、B 的帶標頭節點雙向環狀鏈結串列」圖示。<br>3. 若 <code>ptr</code> 指向雙向鏈結串列中的任一節點，請寫出涉及 <code>llink</code> 與 <code>rlink</code> 的基本指標恆等式。"
  },
  {
    "q": 28, "score": 5,
    "title": "（5%）雙向環狀鏈結串列的插入函數 dinsert 實作與指標順序驗證",
    "prompt": "請撰寫 C 函數 <code>void dinsert(node_pointer node, node_pointer newnode)</code>，將新節點 <code>newnode</code> 插入到雙向環狀鏈結串列中節點 <code>node</code> 的右側（<code>rlink</code> 方向）。請在程式碼後逐行說明每個指標賦值的意義，並說明為何此函數在「串列原本為空（<code>node</code> 為標頭節點且指向自己）」時依然完全適用，不需額外的 <code>if-else</code> 判斷。"
  },
  {
    "q": 29, "score": 5,
    "title": "（5%）雙向環狀鏈結串列的刪除函數 ddelete 實作與安全性檢查",
    "prompt": "請撰寫 C 函數 <code>void ddelete(node_pointer node, node_pointer deleted)</code>，從標頭節點為 <code>node</code> 的雙向環狀鏈結串列中刪除節點 <code>deleted</code>。請說明：<br>1. 函數開頭檢查 <code>if (node == deleted)</code> 的必要性為何？若未檢查而直接刪除標頭節點，會對串列造成什麼破壞？<br>2. 刪除一般節點時需修改哪兩個指標欄位？其時間複雜度為何？"
  },
  {
    "q": 30, "score": 5,
    "title": "（5%）鏈結串列各種變形結構的綜合比較與適用情境分析",
    "prompt": "本章共介紹了四種主要的鏈結串列變形：<strong>(1) 單向鏈結串列 (Chain)</strong>、<strong>(2) 不帶標頭節點的環狀鏈結串列</strong>、<strong>(3) 帶標頭節點的環狀鏈結串列</strong>，以及 <strong>(4) 帶標頭節點的雙向環狀鏈結串列</strong>。請從以下四個操作面向比較這四種結構的優缺點與時間複雜度（假設串列有 n 個資料節點）：<br>1. 已知某資料節點指標 <code>p</code>（但不知其前驅節點），欲刪除節點 <code>p</code> 的時間複雜度。<br>2. 搭配 <code>avail</code> 串列，清除整條串列（保留或釋放所有節點）的時間複雜度。<br>3. 空串列與單一節點串列在插入／刪除時是否需要額外的邊界條件判斷。<br>4. 每個節點所需的額外指標空間開銷。"
  }
]

print("Counts:", len(single_questions), len(multi_questions), len(essay_questions))

html_template = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>資料結構 Chapter 4 Lists 綜合測驗 · 作答與批改</title>
<style>
* {{ box-sizing: border-box; font-family: 'Segoe UI', 'Noto Sans TC', system-ui, sans-serif; }}
body {{
  background: #f4f7fb; margin: 0; padding: 2rem 1rem;
  display: flex; flex-direction: column; align-items: center;
}}
.container {{
  max-width: 1000px; width: 100%; background: #fff;
  border-radius: 28px; box-shadow: 0 20px 40px rgba(0,20,50,0.08);
  padding: 2rem 2rem 1.5rem;
}}
h1 {{
  font-size: 1.9rem; font-weight: 600; margin: 0 0 0.25rem;
  color: #0b2b4a; letter-spacing: -0.5px; display: flex;
  align-items: center; gap: 8px;
}}
h2 {{
  font-size: 1.3rem; font-weight: 600; color: #0b2b4a;
  margin: 2.2rem 0 1rem; padding: 0.45rem 0.9rem;
  border-left: 4px solid #3b82f6; border-bottom: 2px solid #dbeafe;
  background: #f8fbff; border-radius: 0 8px 0 0;
}}
.subhead {{
  color: #4a5f73; font-size: 0.98rem; margin-bottom: 1.5rem;
  background: #f0f7ff; border-left: 4px solid #3b82f6;
  border-radius: 0 10px 10px 0; padding: 0.7rem 1rem;
  line-height: 1.6;
}}
.question-card {{
  background: #fff; border: 1px solid #e2eaf2; border-radius: 18px;
  padding: 1.4rem 1.6rem 1.2rem; margin-bottom: 1.2rem;
  transition: box-shadow 0.15s, border-color 0.2s;
}}
.question-card:hover {{
  border-color: #b9d4f0; box-shadow: 0 4px 14px rgba(59,130,246,0.06);
}}
fieldset.question-card {{
  border: 1px solid #e2eaf2; margin-inline: 0; min-inline-size: 0;
}}
.q-title {{
  font-weight: 600; font-size: 1.08rem; color: #0e2e4a;
  margin-bottom: 0.85rem; display: flex; gap: 10px; align-items: flex-start;
  line-height: 1.55; padding: 0;
}}
.q-title-text {{
  flex: 1;
}}
.q-title .num {{
  background: #dbeafe; color: #1e4a8c; border-radius: 40px;
  padding: 0.05rem 0.8rem; font-size: 0.9rem; font-weight: 600;
  display: inline-flex; align-items: center; justify-content: center;
  white-space: nowrap; height: 26px; flex-shrink: 0; margin-top: 2px;
}}
pre {{
  background: #f4f8fd; border: 1px solid #d9e6f5; border-radius: 10px;
  padding: 0.75rem 1rem; font-family: 'Consolas', 'Monaco', monospace;
  font-size: 0.9rem; color: #0f2942; overflow-x: auto; margin: 0.6rem 0;
  line-height: 1.45; font-weight: 400;
}}
code {{
  font-family: 'Consolas', 'Monaco', monospace;
  background: #eef4fc; padding: 0.1rem 0.35rem; border-radius: 5px;
  font-size: 0.92em; color: #163b66;
}}
pre code {{ background: none; padding: 0; }}
.options {{
  display: flex; flex-direction: column; gap: 0.55rem; margin-top: 0.4rem;
}}
.option-item {{
  display: flex; align-items: flex-start; gap: 10px;
  background: #f9fcff; border-radius: 12px; padding: 0.6rem 0.9rem;
  border: 1px solid transparent; cursor: pointer;
  transition: background 0.15s, border-color 0.1s;
}}
.option-item:hover {{ background: #edf5fe; border-color: #c5ddf8; }}
.option-item input[type="checkbox"],
.option-item input[type="radio"] {{
  margin-top: 3px; width: 18px; height: 18px;
  accent-color: #2563eb; cursor: pointer; flex-shrink: 0;
}}
.option-text {{
  font-size: 0.97rem; color: #1f3a57; line-height: 1.5;
  word-break: break-word; flex: 1;
}}
.option-text strong {{ color: #0b2b4a; font-weight: 600; }}
.prompt {{
  color: #1f3a57; font-size: 0.98rem; line-height: 1.65;
  margin-bottom: 0.9rem;
}}
.essay-input {{
  width: 100%; background: #fff; border: 1px solid #e2eaf2;
  border-radius: 12px; padding: 0.9rem 1rem; font-size: 0.97rem;
  line-height: 1.6; color: #0e2e4a; resize: vertical;
  transition: border-color 0.15s, box-shadow 0.15s;
}}
.essay-input:focus {{
  outline: none; border-color: #8bb2dd;
  box-shadow: 0 0 0 3px rgba(59,130,246,0.12);
}}
.essay-answer {{
  background: #f9fcff; border: 1px solid #d7e5f5; border-radius: 12px;
  padding: 0.9rem 1rem; white-space: pre-wrap; color: #1f3a57;
  font-size: 0.97rem; line-height: 1.6;
}}
.essay-answer.empty {{ color: #8a9bb0; font-style: italic; }}
.mcq-result {{
  margin-top: 0.85rem; padding: 0.75rem 1rem; border-radius: 10px;
  font-size: 0.94rem; line-height: 1.6; white-space: pre-line;
}}
.mcq-result.correct {{
  background: #e4f5ea; color: #1e7a4b; border-left: 4px solid #34a853;
}}
.mcq-result.partial {{
  background: #fff7e0; color: #8a6100; border-left: 4px solid #e0a800;
}}
.mcq-result.wrong {{
  background: #fdeaea; color: #a12c2c; border-left: 4px solid #d9534f;
}}
.mcq-result.unanswered {{
  background: #f1f4f8; color: #6b7e92; border-left: 4px solid #b9cee8;
}}
.actions {{
  display: flex; flex-wrap: wrap; gap: 0.85rem;
  justify-content: flex-end; align-items: center;
  margin-top: 2rem; padding-top: 1.5rem; border-top: 1px solid #d7e3ef;
}}
button {{
  background: #fff; border: 1.5px solid #b9cee8;
  padding: 0.7rem 1.8rem; border-radius: 40px;
  font-size: 1rem; font-weight: 500; color: #1d4b7c;
  cursor: pointer; display: inline-flex; align-items: center;
  gap: 6px; white-space: nowrap;
  transition: background 0.15s, border-color 0.15s;
}}
button:hover {{ background: #eaf2fd; border-color: #8bb2dd; }}
button.primary {{
  background: #1e4b8c; border-color: #1e4b8c; color: #fff;
  box-shadow: 0 6px 14px rgba(30,75,140,0.2);
}}
button.primary:hover {{ background: #123a6b; border-color: #123a6b; }}
button:disabled {{
  background: #7b93b3; border-color: #7b93b3; cursor: default; box-shadow: none;
}}
.copy-status {{
  font-size: 0.9rem; color: #1e7a4b; background: #e4f5ea;
  padding: 0.4rem 1rem; border-radius: 40px;
  opacity: 0; transition: opacity 0.25s; font-weight: 500;
}}
.copy-status.show {{ opacity: 1; }}
.footer-note {{ font-size: 0.82rem; color: #6b7e92; text-align: right; margin-top: 1rem; }}
@media (max-width: 550px) {{
  .container {{ padding: 1.5rem 1rem; }}
  .q-title {{ flex-direction: column; gap: 4px; }}
  .actions {{ flex-direction: column; align-items: stretch; }}
  button {{ flex: 1; justify-content: center; }}
}}
</style>
</head>
<body>
<div class="container">
  <h1>📋 資料結構 Chapter 4 Lists 綜合測驗</h1>
  <div class="subhead">
    總題數 100 題 · 總分 240 分（單選 50 題 × 1 分 + 多選 20 題 × 2 分 + 申論 30 題 × 5 分）<br>
    作答完畢後點擊「交卷」，單選與多選將自動批改並顯示解析，申論題可一鍵複製貼給 AI 批閱。
  </div>

  <h2>甲、單選題（共 50 題，每題 1 分，合計 50 分；不倒扣）</h2>
  <div id="single-container"></div>
  <div id="single-total" class="subhead" hidden></div>

  <h2>乙、多選題（共 20 題，每題 2 分，合計 40 分；每錯一個選項扣 0.4 分，最低 0 分）</h2>
  <div id="multi-container"></div>
  <div id="multi-total" class="subhead" hidden></div>

  <h2>丙、申論題（共 30 題，每題 5 分，合計 150 分）</h2>
  <div id="essay-container"></div>

  <div class="actions">
    <div id="copy-status" class="copy-status">✅ 已複製！貼給 AI 批閱吧</div>
    <button class="primary" id="submit-btn">交卷</button>
    <button class="primary" id="copy-essay" hidden>📎 一鍵複製申論作答</button>
    <button class="primary" id="copy-all" hidden>📋 一鍵複製全部題目與作答</button>
  </div>
  <div class="footer-note">單選與多選交卷後自動批改 · 可複製申論作答或全部題目與作答給 AI 批閱</div>
</div>

<script>
const singleData = {json.dumps(single_questions, ensure_ascii=False)};
const multiData = {json.dumps(multi_questions, ensure_ascii=False)};
const essayData = {json.dumps(essay_questions, ensure_ascii=False)};

const letters4 = ['A', 'B', 'C', 'D'];
const letters5 = ['A', 'B', 'C', 'D', 'E'];

function renderQuiz() {{
  const sCont = document.getElementById('single-container');
  sCont.innerHTML = singleData.map(q => {{
    const optsHtml = q.opts.map((opt, idx) => `
      <label class="option-item">
        <input type="radio" name="s${{q.q}}" value="${{letters4[idx]}}">
        <span class="option-text"><strong>${{letters4[idx]}}.</strong> ${{opt}}</span>
      </label>
    `).join('');
    return `
      <fieldset class="single question-card" data-q="${{q.q}}" data-score="${{q.score}}" data-answer="${{q.ans}}" data-explanation="${{q.exp.replace(/"/g, '&quot;')}}">
        <legend class="q-title"><span class="num">${{q.q}}</span><span class="q-title-text">${{q.text}}</span></legend>
        <div class="options">${{optsHtml}}</div>
        <div class="mcq-result" hidden></div>
      </fieldset>
    `;
  }}).join('');

  const mCont = document.getElementById('multi-container');
  mCont.innerHTML = multiData.map(q => {{
    const optsHtml = q.opts.map((opt, idx) => `
      <label class="option-item">
        <input type="checkbox" name="m${{q.q}}" value="${{letters5[idx]}}">
        <span class="option-text"><strong>${{letters5[idx]}}.</strong> ${{opt}}</span>
      </label>
    `).join('');
    return `
      <fieldset class="multi question-card" data-q="${{q.q}}" data-score="${{q.score}}" data-answer="${{q.ans}}" data-explanation="${{q.exp.replace(/"/g, '&quot;')}}">
        <legend class="q-title"><span class="num">${{q.q}}</span><span class="q-title-text">${{q.text}}</span></legend>
        <div class="options">${{optsHtml}}</div>
        <div class="mcq-result" hidden></div>
      </fieldset>
    `;
  }}).join('');

  const eCont = document.getElementById('essay-container');
  eCont.innerHTML = essayData.map(q => `
    <section class="essay question-card" data-q="${{q.q}}" data-score="${{q.score}}">
      <h3 class="q-title"><span class="num">${{q.q}}</span><span class="q-title-text">${{q.title}}</span></h3>
      <div class="prompt">${{q.prompt}}</div>
      <textarea class="essay-input" name="e${{q.q}}" rows="7" placeholder="請在此作答"></textarea>
      <div class="essay-answer" hidden></div>
    </section>
  `).join('');
}}

renderQuiz();

function gradeSingle() {{
  let total = 0;
  document.querySelectorAll('.single').forEach(fs => {{
    const score = Number(fs.dataset.score || 1);
    const answer = (fs.dataset.answer || '').trim().toUpperCase();
    const picked = fs.querySelector('input[type="radio"]:checked');
    const selected = picked ? picked.value.toUpperCase() : '';

    const isCorrect = selected !== '' && selected === answer;
    const got = isCorrect ? score : 0;
    total += got;

    fs.querySelectorAll('input').forEach(r => {{ r.disabled = true; }});

    const result = fs.querySelector('.mcq-result');
    result.hidden = false;
    result.className = 'mcq-result ' + (selected === '' ? 'unanswered' : isCorrect ? 'correct' : 'wrong');
    result.textContent =
      `得分：${{Number(got.toFixed(1))}} / ${{score}}\\n` +
      `你的答案：${{selected || '未作答'}}\\n` +
      `正確答案：${{answer}}\\n` +
      `結果：${{selected === '' ? '未作答' : isCorrect ? '答對' : '答錯'}}\\n` +
      `解析：${{fs.dataset.explanation || ''}}`;
  }});

  const totalEl = document.querySelector('#single-total');
  if (totalEl) {{
    totalEl.hidden = false;
    totalEl.textContent = `單選題總得分：${{Number(total.toFixed(1))}} / 50 分`;
  }}
}}

function gradeMulti() {{
  let total = 0;
  document.querySelectorAll('.multi').forEach(fs => {{
    const score = Number(fs.dataset.score || 2);
    const answerStr = (fs.dataset.answer || '').toUpperCase();
    const answerSet = new Set(answerStr.split(''));

    const selectedArr = Array.from(
      fs.querySelectorAll('input[type="checkbox"]:checked')
    ).map(cb => cb.value.toUpperCase()).sort();
    const selectedSet = new Set(selectedArr);

    let got = 0, wrongCount = 0, resultText = '', statusClass = 'unanswered';
    const missed = [], extra = [];

    if (selectedSet.size === 0) {{
      got = 0;
      resultText = '未作答';
      statusClass = 'unanswered';
    }} else {{
      answerSet.forEach(v => {{ if (!selectedSet.has(v)) {{ wrongCount++; missed.push(v); }} }});
      selectedSet.forEach(v => {{ if (!answerSet.has(v)) {{ wrongCount++; extra.push(v); }} }});

      got = Math.max(0, score - wrongCount * (score / 5));
      if (wrongCount === 0) {{
        resultText = '答對';
        statusClass = 'correct';
      }} else if (got > 0) {{
        resultText = '部分正確';
        statusClass = 'partial';
      }} else {{
        resultText = '答錯';
        statusClass = 'wrong';
      }}
    }}

    total += got;
    fs.querySelectorAll('input').forEach(cb => {{ cb.disabled = true; }});

    let detailStr = '—';
    if (selectedSet.size > 0) {{
      const notes = [];
      if (missed.length) notes.push(`漏選 ${{missed.join(', ')}}`);
      if (extra.length) notes.push(`多選 ${{extra.join(', ')}}`);
      detailStr = wrongCount === 0 ? '0' : `${{wrongCount}}（${{notes.join('；')}}）`;
    }}

    const result = fs.querySelector('.mcq-result');
    result.hidden = false;
    result.className = 'mcq-result ' + statusClass;
    result.textContent =
      `得分：${{Number(got.toFixed(1))}} / ${{score}}\\n` +
      `你的答案：${{selectedArr.length ? selectedArr.join(', ') : '未作答'}}\\n` +
      `正確答案：${{answerStr.split('').join(', ')}}\\n` +
      `錯誤選項數：${{detailStr}}\\n` +
      `結果：${{resultText}}\\n` +
      `解析：${{fs.dataset.explanation || ''}}`;
  }});

  const totalEl = document.querySelector('#multi-total');
  if (totalEl) {{
    totalEl.hidden = false;
    totalEl.textContent = `多選題總得分：${{Number(total.toFixed(1))}} / 40 分`;
  }}
}}

function renderEssaysReadOnly() {{
  document.querySelectorAll('.essay').forEach(sec => {{
    const ta = sec.querySelector('.essay-input');
    const answerBox = sec.querySelector('.essay-answer');
    const val = ta.value.trim();
    if (val) {{
      answerBox.textContent = val;
      answerBox.className = 'essay-answer';
    }} else {{
      answerBox.textContent = '（未作答）';
      answerBox.className = 'essay-answer empty';
    }}
    answerBox.hidden = false;
    ta.hidden = true;
  }});
}}

function submitExam() {{
  gradeSingle();
  gradeMulti();
  renderEssaysReadOnly();
  document.querySelector('#copy-essay').hidden = false;
  document.querySelector('#copy-all').hidden = false;
  const btn = document.querySelector('#submit-btn');
  btn.disabled = true;
  btn.textContent = '已交卷';
}}

function htmlMathToPlainText(root) {{
  const clone = root.cloneNode(true);
  const supMap = {{ '0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','n':'ⁿ','+':'⁺','-':'⁻','(':'⁽',')':'⁾' }};
  const subMap = {{ '0':'₀','1':'₁','2':'₂','3':'₃','4':'₄','5':'₅','6':'₆','7':'₇','8':'₈','9':'₉','+':'₊','-':'₋','(':'₍',')':'₎','m':'ₘ','n':'ₙ','i':'ᵢ','j':'ⱼ' }};
  clone.querySelectorAll('sup').forEach(el => {{
    el.replaceWith(el.textContent.split('').map(c => supMap[c] || ('^' + c)).join(''));
  }});
  clone.querySelectorAll('sub').forEach(el => {{
    el.replaceWith(el.textContent.split('').map(c => subMap[c] || ('_' + c)).join(''));
  }});
  clone.querySelectorAll('br').forEach(el => el.replaceWith('\\n'));
  clone.querySelectorAll('pre').forEach(el => {{
    el.replaceWith('\\n' + el.textContent + '\\n');
  }});
  return clone.textContent;
}}

function getSelectedSingle(fs) {{
  const picked = fs.querySelector('input[type="radio"]:checked');
  return picked ? picked.value.toUpperCase() : '（未作答）';
}}

function getSelectedMulti(fs) {{
  const arr = Array.from(
    fs.querySelectorAll('input[type="checkbox"]:checked')
  ).map(cb => cb.value.toUpperCase()).sort();
  return arr.length ? arr.join(', ') : '（未作答）';
}}

function getOptionsText(fs) {{
  const opts = [];
  fs.querySelectorAll('.option-item').forEach(label => {{
    const text = htmlMathToPlainText(label.querySelector('.option-text')).trim();
    opts.push(text);
  }});
  return opts.join('\\n');
}}

function collectEssayText() {{
  const parts = [
    '【申論題作答】' + document.title,
    '配分：共 150 分（共 30 題，每題 5 分）',
    '',
    '請依各題配分批閱，指出正確點、錯誤點與改進建議。',
    ''
  ];

  document.querySelectorAll('.essay').forEach(sec => {{
    const no = sec.dataset.q, score = sec.dataset.score;
    const titleEl = sec.querySelector('.q-title-text') || sec.querySelector('h3');
    const titleText = htmlMathToPlainText(titleEl).trim();
    const promptHTML = sec.querySelector('.prompt');
    const promptText = promptHTML ? htmlMathToPlainText(promptHTML).trim() : '';
    const answer = sec.querySelector('.essay-answer')?.textContent.trim() || '（未作答）';

    parts.push(`${{no}}.（${{score}}%）`, '題目：', titleText);
    if (promptText) parts.push(promptText);
    parts.push('作答：', answer, '');
  }});

  return parts.join('\\n');
}}

function collectAllText() {{
  const parts = [];
  parts.push('【全部題目與作答】' + document.title);
  parts.push('配分：總分 240 分（單選 50 題 × 1 分 + 多選 20 題 × 2 分 + 申論 30 題 × 5 分）');
  parts.push('說明：以下為全部題目與學生作答，未包含正確答案與解析。');
  parts.push('');

  parts.push('════════════════════════');
  parts.push('甲、單選題（共 50 題，每題 1 分）');
  parts.push('════════════════════════');
  parts.push('');
  document.querySelectorAll('.single').forEach(fs => {{
    const no = fs.dataset.q;
    const score = fs.dataset.score;
    const titleEl = fs.querySelector('.q-title-text') || fs.querySelector('legend');
    const title = htmlMathToPlainText(titleEl).trim();
    parts.push(`${{no}}.（${{score}} 分）`);
    parts.push('題目：');
    parts.push(title);
    parts.push('選項：');
    parts.push(getOptionsText(fs));
    parts.push('你的作答：');
    parts.push(getSelectedSingle(fs));
    parts.push('');
  }});

  parts.push('════════════════════════');
  parts.push('乙、多選題（共 20 題，每題 2 分）');
  parts.push('════════════════════════');
  parts.push('');
  document.querySelectorAll('.multi').forEach(fs => {{
    const no = fs.dataset.q;
    const score = fs.dataset.score;
    const titleEl = fs.querySelector('.q-title-text') || fs.querySelector('legend');
    const title = htmlMathToPlainText(titleEl).trim();
    parts.push(`${{no}}.（${{score}} 分）`);
    parts.push('題目：');
    parts.push(title);
    parts.push('選項：');
    parts.push(getOptionsText(fs));
    parts.push('你的作答：');
    parts.push(getSelectedMulti(fs));
    parts.push('');
  }});

  parts.push('════════════════════════');
  parts.push('丙、申論題（共 30 題，每題 5 分）');
  parts.push('════════════════════════');
  parts.push('');
  document.querySelectorAll('.essay').forEach(sec => {{
    const no = sec.dataset.q;
    const score = sec.dataset.score;
    const titleEl = sec.querySelector('.q-title-text') || sec.querySelector('h3');
    const titleText = htmlMathToPlainText(titleEl).trim();
    const promptHTML = sec.querySelector('.prompt');
    const promptText = promptHTML ? htmlMathToPlainText(promptHTML).trim() : '';
    const answer = sec.querySelector('.essay-answer')?.textContent.trim() || '（未作答）';

    parts.push(`${{no}}.（${{score}}%）`);
    parts.push('題目：');
    parts.push(titleText);
    if (promptText) parts.push(promptText);
    parts.push('你的作答：');
    parts.push(answer);
    parts.push('');
  }});

  return parts.join('\\n');
}}

async function copyTextWithFeedback(text, btnSelector) {{
  try {{
    await navigator.clipboard.writeText(text);
  }} catch (e) {{
    const ta = document.createElement('textarea');
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    ta.remove();
  }}
  const btn = document.querySelector(btnSelector);
  const old = btn.textContent;
  btn.textContent = '已複製';
  const statusEl = document.querySelector('#copy-status');
  if (statusEl) statusEl.classList.add('show');
  setTimeout(() => {{
    btn.textContent = old;
    if (statusEl) statusEl.classList.remove('show');
  }}, 1500);
}}

document.querySelector('#submit-btn').addEventListener('click', submitExam);
document.querySelector('#copy-essay').addEventListener('click', () => {{
  copyTextWithFeedback(collectEssayText(), '#copy-essay');
}});
document.querySelector('#copy-all').addEventListener('click', () => {{
  copyTextWithFeedback(collectAllText(), '#copy-all');
}});
</script>
</body>
</html>
"""

with open("Data_Structures_Ch4_Lists_Exam.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("HTML saved successfully.")


```

```text
Counts: 50 20 30
HTML saved successfully.


```

您的單一 HTML 作答考卷檔案（共 100 題、滿分 240 分，含自動批改與雙一鍵複製功能）已生成完畢


### 考卷規格與功能說明

* **題數與配分**：全卷共 **100 題**，總分 **240 分**（甲、單選題 50 題 × 1 分 = 50 分；乙、多選題 20 題 × 2 分 = 40 分，每錯一選項扣 0.4 分、最低 0 分；丙、申論題 30 題 × 5 分 = 150 分），完全依據《Lists.pdf》8 大單元權重與易中難比例命題。


* **交卷與自動批改**：點擊頁面底部「交卷」按鈕後，單選題與多選題會立即鎖定選項、計算得分，並顯示每題正誤、你的答案、正確答案與陷阱解析；申論題則轉為唯讀作答檢視區（未填寫顯示「（未作答）」）。


* **雙一鍵複製按鈕**：交卷後會自動顯示「📎 一鍵複製申論作答」與「📋 一鍵複製全部題目與作答」兩個按鈕，並自動將上標／下標轉為純文字格式（且不含標準答案與解析），可直接貼上進行批閱與檢討。



---

### 教師參考解答與批改提示

#### 甲、單選題答案與評分（每題 1 分，答錯不倒扣）

1. **B**｜解析：`&` 為取址運算子、`*` 為反參考運算子，A 與 C 對調用途，D 直接修改指標位址（單元 1）。


2. **C**｜解析：`malloc` 於執行時期從 heap 配置空間，不足時回傳 `NULL`；`free(ptr)` 不會自動將 `ptr` 設為 `NULL`（單元 1）。


3. **D**｜解析 `(float *)pi` 僅進行指標型別轉型，未重新配置空間，跨型別指標轉換應使用明確型別轉型（單元 1）。


4. **A**｜解析：`!(ptr)` 在 `ptr == NULL` 時為真，配置失敗回傳 `NULL` 即代表記憶體已滿（單元 1）。


5. **B**｜解析：C 語言省略函數回傳型別預設為 `int`，若實際回傳指標可能造成型別混淆錯誤（單元 1）。


6. **C**｜解析：鏈結表示法節點可分散儲存，任意插入與刪除不需大量搬移元素（單元 2）。


7. **A**｜解析：自我參考結構在內部宣告指向自身結構型別的指標成員以串接節點（單元 2）。


8. **D**｜解析：`ptr→data` 等同於 `(*ptr).data`；`*ptr.data` 因運算子優先權不同會編譯錯誤（單元 2）。


9. **B**｜解析：須先連接新節點 `temp→link = node→link`，再修改 `node→link = temp`，否則後續串列位址會遺失（單元 2）。


10. **C**｜解析：`trail == NULL` 表示欲刪除節點為首節點，須更新頭指標 `*ptr = (*ptr)→link`（單元 2）。


11. **A**｜解析：Chain 為尾節點 `link` 為 `NULL` 的單向鏈結串列，走訪長度 n 時間為 O(n)（單元 2）。


12. **D**｜解析：第 2 次疊代後 `trail` 指向 10、`middle` 指向 20、`lead` 指向 30，且 `20→link = 10`（單元 2）。


13. **B**｜解析：`concatenate` 須從 `ptr1` 走訪至尾端共 m 個節點，時間複雜度為 O(m)（單元 2）。


14. **C**｜解析：`concatenate` 直接修改 `ptr1` 尾節點指標指向 `ptr2`，未配置新節點（單元 2）。


15. **A**｜解析：動態鏈結多堆疊／多佇列只要系統尚有可用記憶體即可新增資料，免除搬移陣列成本（單元 3）。


16. **D**｜解析：Push 時先令 `temp→link = *top`，再更新 `*top = temp`（單元 3）。


17. **B**｜解析：指標方向由 `front` 指向 `rear`，故從 `rear` 加入、從 `front` 刪除皆可 O(1) 完成（單元 3）。


18. **C**｜解析：空佇列時 `*front` 為 `NULL`，進入 `else` 分支使 `*front` 與 `*rear` 皆指向 `temp`（單元 3）。


19. **A**｜解析：單節點刪除後 `*front` 變為 `NULL`，但此版 `deleteq` 未傳入 `rear` 故 `rear` 仍指向舊位址（單元 3）。


20. **D**｜解析：每個堆疊需 1 個 `top` 指標，每個佇列需 `front` 與 `rear` 兩個指標（單元 3）。


21. **B**｜解析：若先 `free(*top)` 再讀取 `(*top)→link` 屬於存取已釋放記憶體的未定義行為（單元 3）。


22. **C**｜解析：多項式串列僅存非零項之 `coef`、`expon`、`link`，且依指數嚴格遞減排列（單元 4）。


23. **A**｜解析：預先配置虛擬起始節點可統一 `attach` 邏輯，省去判斷結果串列是否為空（單元 4）。


24. **B**｜解析：指數交錯排列時比較次數最多 m + n − 1 次，無抵銷時最多建立 m + n 個新節點（單元 4）。


25. **D**｜解析：引入標頭節點可避免將零多項式作為特例單獨處理（單元 4）。


26. **C**｜解析：標頭節點 `coef` 值無關緊要，當兩指標同時回到標頭節點（`expon == -1` 且 `starta == a`）即結束（單元 4）。


27. **A**｜解析：`a→expon` 為 -1 小於 `b→expon` 的 0，`COMPARE(-1, 0)` 回傳 -1，繼續附加 B 的剩餘項（單元 4）。


28. **D**｜解析：`ptr` 指向尾節點時，`(*ptr)→link` 即首節點，前端與尾端插入皆僅需修改常數個指標（單元 4）。


29. **B**｜解析：帶標頭節點的零多項式仍包含 1 個標頭節點，`do-while` 執行 1 次回傳 1（單元 4）。


30. **C**｜解析：`avail` 串列將已釋放節點串接為單向 chain 供重複利用，減少 `malloc` 與 `free` 呼叫（單元 5）。


31. **A**｜解析：`get_node` 優先從 `avail` 前端取節點，僅在 `avail == NULL` 時才呼叫 `malloc`（單元 5）。


32. **D**｜解析：`ret_node` 將歸還節點插入 `avail` 最前端，順序為 `P → N1 → N2 → NULL`，時間 O(1)（單元 5）。


33. **B**｜解析：`temp` 指向 A，將 C 的 `link` 接向 `avail`（X），`avail` 改指 A，結果為 `A → B → C → X → NULL`（單元 5）。


34. **C**｜解析：矩陣運算中非零項數量會動態改變，鏈結表示法適合彈性增刪中間結果（單元 6）。


35. **A**｜解析：列／行共用 `max(r, c)` 個標頭節點，加上 1 個儲存維度的主標頭節點，共 `max(r, c) + 1` 個（單元 6）。


36. **D**｜解析：`down` 串同行、`right` 串同列，`head node` 透過 `u.next` 串成環狀串列（單元 6）。


37. **B**｜解析：讀取階段利用尚未串接的 `hdnode[col]→u.next` 暫存該行目前最後一個節點（單元 6）。


38. **C**｜解析：`mread` 初始化標頭並讀入非零項需 O(max(r, c) + t)；`merase` 逐節點釋放需 O(r + c + t)（單元 6）。


39. **A**｜解析：每列皆為帶標頭節點 `head` 的環狀串列，走訪回 `head` 即結束該列（單元 6）。


40. **D**｜解析：等價關係必須同時滿足反身性、對稱性與遞移性（單元 7）。


41. **B**｜解析：基於對稱性，將 `j` 插入 `seq[i]` 且將 `i` 插入 `seq[j]`，確保雙向皆可走訪（單元 7）。


42. **C**｜解析：每次採前端插入，故 `seq[4]` 為 `2 → 0 → NULL`，`seq[3]` 為 `5 → 1 → NULL`（單元 7）。


43. **A**｜解析：`out[j]` 標記元素是否尚未輸出，`top` 作為待展開鄰居的堆疊頂端指標（單元 7）。


44. **D**｜解析：直接利用 Phase 1 已配置的節點修改 `link` 串成堆疊，Phase 2 零額外記憶體配置（單元 7）。


45. **B**｜解析：雙向鏈結串列至少含 `llink`、`item`、`rlink` 三欄位，可雙向移動（單元 8）。


46. **C**｜解析：空雙向環狀串列僅含標頭節點，且 `ptr→llink == ptr`、`ptr→rlink == ptr`（單元 8）。


47. **A**｜解析：任一節點的左鄰右連與右鄰左連皆指回自己（單元 8）。


48. **D**｜解析：先覆寫 `node→rlink = newnode` 會使下一行變成 `newnode→llink = newnode`，破壞原後繼節點的 `llink`（單元 8）。


49. **B**｜解析：刪除唯一資料節點後，標頭節點的 `rlink` 與 `llink` 皆自動指回自己（單元 8）。


50. **C**｜解析：雙向串列可由 `target→llink` 在 O(1) 找到前驅節點；單向串列則須從頭走訪 O(n)（單元 8）。



---

#### 乙、多選題答案與評分（每題 2 分，每錯一選項扣 0.4 分，最低 0 分）

1. **ACD**｜解析：B 錯（記憶體不足回傳 `NULL` 不會等待）；E 錯（`free` 後存取 `*pi` 為未定義行為）（單元 1）。


2. **BDE**｜解析：A 錯（`pi` 存 `i` 的位址，`&pi` 是指標變數自身位址）；C 錯（`&(*pi)` 為 `i` 的位址而非數值 10）（單元 1）。


3. **ABDE**｜解析：C 錯（鏈結表示法節點邏輯順序不需與記憶體位址高低順序一致）（單元 2）。


4. **BC**｜解析：A 錯（不需搬移資料）；D 錯（單向串列無前驅指標無法 O(1) 刪除）；E 錯（刪除首節點須更新頭指標）（單元 2）。


5. **ACDE**｜解析：B 錯（反轉長度 n 的單向鏈結串列時間複雜度為 O(n)）（單元 2）。


6. **ABE**｜解析：C 錯（單向鏈結串列存取第 k 個節點需 O(k)）；D 錯（陣列預先配置固定空間可能造成浪費）（單元 2）。


7. **ACD**｜解析：B 錯（佇列連結方向由 `front` 指向 `rear`）；E 錯（無 `rear` 指標則 enqueue 需走訪 O(n)）（單元 3）。


8. **BCE**｜解析：依序 Push 10, 20, 30 後為 `30 → 20 → 10 → NULL`，Pop 一次彈出 30，剩 `20 → 10 → NULL`（單元 3）。


9. **ABD**｜解析：C 錯（一般 dequeue 不移動 `rear`）；E 錯（記憶體耗盡時 `malloc` 仍會回傳 `NULL`）（單元 3）。


10. **ABCE**｜解析：D 錯（`padd` 透過 `attach` 建立新節點，不修改原多項式）（單元 4）。


11. **BCD**｜解析：A 錯（最後節點指向首節點）；E 錯（兩零多項式進入迴圈即觸發 `starta == a` 正常終止）（單元 4）。


12. **AC**｜解析：`x^8` 係數相加為 0 不建立節點，故 `d` 含標頭節點與 `11x^14`、`10x^6`、`1` 共 4 節點，且為環狀結構（單元 4）。


13. **ABD**｜解析：C 錯（對 `avail` 內的節點呼叫系統 `free()` 會破壞串列）；E 錯（逐節點 `free()` 為 O(n)）（單元 5）。


14. **CE**｜解析：`ret_node` 採前端插入，故 `avail` 為 `P4 → P2 → NULL`；再次 `get_node()` 取出前端 `P4` 給 Q（單元 5）。


15. **ABDE**｜解析：C 錯（3 × 5 矩陣共用標頭節點為 `max(3, 5) = 5` 個加上 1 個主標頭節點，共 6 個）（單元 6）。


16. **BCE**｜解析：第一個 `for` 迴圈釋放 3 個列與 `hdnode[0..2]`，第二個 `while` 迴圈釋放剩餘的 `hdnode[3..4]`（單元 6）。


17. **ACD**｜解析：B 錯（`out[j]` 可避免重複走訪，不會無窮迴圈）；E 錯（兩階段總時間複雜度為 O(m + n)）（單元 7）。


18. **BCE**｜解析：共 3 個等價類；處理完 0 的等價類 `{0, 2, 4, 7, 11}` 後，下一個未輸出起始索引為 `i = 1`（單元 7）。


19. **ABDE**｜解析：C 錯（雙向環狀串列無 `NULL` 指標，首尾透過標頭節點相連）（單元 8）。


20. **ACD**｜解析：插入 C 至 A 右側得 `head ⇄ A ⇄ C ⇄ B ⇄ head`，再刪除 A 得 `head ⇄ C ⇄ B ⇄ head`（單元 8）。



---

#### 丙、申論題參考解答與批改提示（每題 5 分）

1. **指標運算子與動態記憶體配置基礎（單元 1）**
* **參考重點**：(1) `&` 為取址運算子，回傳變數記憶體位址；`*` 為反參考運算子，存取指標所指位址之內容。宣告與操作：`int x, *px; px = &x; *px = 50;`（2.5 分）。(2) 指標未指向物件時設為 `NULL` 可避免誤用野指標（dangling/wild pointer）修改非預期記憶體；跨型別指標轉換使用明確型別轉型（如 `(float *)pi`）可避免指標大小與型別解讀混淆（如省略函數回傳型別預設為 `int` 的風險）（2.5 分）。




2. **動態記憶體配置程式碼追蹤與錯誤診斷（單元 1）**
* **參考重點**：(1) `p1` 與 `p2` 同時指向 `malloc` 配置的同一塊 `sizeof(int)` 堆積區空間（存有 100），共配置 1 塊空間（2 分）。(2) `free(p1)` 已將該區塊歸還系統，`p2` 成為迷途指標 (dangling pointer)，存取 `*p2` 屬於存取已釋放記憶體的未定義行為；應在 `free(p1)` 後同時將 `p2 = NULL`，並於存取前檢查 `if (p2 != NULL)`（3 分）。




3. **有序串列的循序陣列與鏈結表示法比較（單元 2）**
* **參考重點**：(1) 陣列須連續記憶體且物理順序與邏輯順序相同；鏈結串列可分散存放，由 `link` 維持邏輯順序（1.5 分）。(2) 陣列插入 `mat` 須將 `sat`、`vat` 右移一格（O(n)）；鏈結串列配置 `mat` 節點後修改 `cat→link` 與 `mat→link`（已知前驅時 O(1)）（1.75 分）。(3) 陣列刪除 `cat` 須將 `sat`、`vat` 左移一格（O(n)）；鏈結串列將 `bat→link` 指向 `sat` 並釋放 `cat`（已知前驅時 O(1)）（1.75 分）。




4. **單向鏈結串列節點結構宣告與雙節點建立追蹤（單元 2）**
* **參考重點**：正確宣告 `typedef struct list_node *list_pointer; typedef struct list_node { int data; list_pointer link; };`（2 分）；`create2()` 正確配置 `first`、`second`，檢查 `IS_FULL`，設定 `second→link = NULL; second→data = 20; first→data = 10; first→link = second; return first;`（3 分）。




5. **單向鏈結串列的插入操作與指標順序分析（單元 2）**
* **參考重點**：(1) `temp→link = node→link; node→link = temp;`（2 分）。(2) 順序顛倒會先使 `node→link = temp`，接著 `temp→link = node→link` 造成 `temp→link` 指向 `temp` 自己形成自環，原本 `node` 之後的節點全部遺失（2 分）。(3) 空串列時執行 `temp→link = NULL; *ptr = temp;`（1 分）。




6. **單向鏈結串列的刪除函數實作與邊界條件（單元 2）**
* **參考重點**：完整撰寫 `if (trail) trail→link = node→link; else *ptr = (*ptr)→link; free(node);`（3 分）；說明 `trail == NULL` 為刪除首節點須更新頭指標 `*ptr`，`trail != NULL` 為刪除中間或尾節點只需繞過 `node`（2 分）。




7. **追蹤反轉單向鏈結串列演算法（單元 2）**
* **參考重點**：第 1 次：`trail=NULL, middle=A, lead=B, A→link=NULL`；第 2 次：`trail=A, middle=B, lead=C, B→link=A`；第 3 次：`trail=B, middle=C, lead=NULL, C→link=B`，回傳 `C`（3.5 分）。時間複雜度 O(n)，額外空間複雜度 O(1)（1.5 分）。




8. **單向鏈結串列串接函數與特殊情境分析（單元 2）**
* **參考重點**：完整撰寫 `if (IS_EMPTY(ptr1)) return ptr2; if (!IS_EMPTY(ptr2)) { for (temp = ptr1; temp→link; temp = temp→link); temp→link = ptr2; } return ptr1;`（2.5 分）。(1) `ptr1 == NULL` 時直接回傳 `ptr2`（1 分）。(2) `concatenate(ptr1, ptr1)` 會使尾節點指回首節點形成環狀鏈結串列，呼叫 `print_list` 會陷入無窮迴圈（1.5 分）。




9. **動態鏈結堆疊的 Push 與 Pop 實作（單元 3）**
* **參考重點**：正確撰寫 `add`（配置 `temp`、`temp→item = item; temp→link = *top; *top = temp;`）與 `delete`（檢查 `IS_EMPTY`、`temp = *top; item = temp→item; *top = temp→link; free(temp); return item;`）（3.5 分）；說明兩者僅在 `top` 端修改常數個指標，不需走訪串列，故皆為 O(1)（1.5 分）。




10. **動態鏈結佇列的 Enqueue 與 Dequeue 實作與指標方向設計（單元 3）**
* **參考重點**：寫出 `addq` 與 `deleteq` 核心指標操作（2.5 分）；論證若改為由 `rear` 指向 `front`，則 `deleteq` 從 `front` 刪除後無法在 O(1) 時間找到新的 `front`（必須從 `rear` 走訪 O(n)），因此連結方向必須由 `front` 指向 `rear` 才能讓雙端操作皆為 O(1)（2.5 分）。




11. **同時管理多個動態鏈結堆疊與佇列的資料結構設計（單元 3）**
* **參考重點**：(1) `stack_pointer top[MAX_STACKS];` 與 `queue_pointer front[MAX_QUEUES], rear[MAX_QUEUES];`，初始全部設為 `NULL`（2 分）。(2) 呼叫 `addq(&front[i], &rear[i], item)`（1.5 分）。(3) 避免共享陣列中某一結構空間滿溢時需耗費 O(n) 搬移相鄰結構的成本，只要系統尚有可用記憶體即可配置（1.5 分）。




12. **以環狀鏈結串列實作單一指標佇列之設計分析（單元 3）**
* **參考重點**：(1) 第一個元素（front）即為 `rear→link`（1 分）。(2) `enqueue`：若空佇列則 `temp→link = temp; rear = temp;`；否則 `temp→link = rear→link; rear→link = temp; rear = temp;`（O(1)）。`dequeue`：取出 `temp = rear→link`，若僅剩 1 節點（`temp == rear`）則 `rear = NULL`，否則 `rear→link = temp→link`，再釋放 `temp`（O(1)）（4 分）。




13. **單向鏈結串列表示多項式與 attach 輔助函數實作（單元 4）**
* **參考重點**：(1) 正確繪製 `a → [3|14] → [2|8] → [1|0|NULL]` 與 `b → [8|14] → [-3|10] → [10|6|NULL]`（2 分）。(2) 正確撰寫 `attach` 配置新節點、設定 `coef` 與 `expon`，並執行 `(*ptr)→link = temp; *ptr = temp;`（3 分）。




14. **多項式加法演算法步驟追蹤與複雜度推導（單元 4）**
* **參考重點**：(1) 比較順序：`14 vs 14`（0，建立 `11x^14`）、`8 vs 10`（-1，建立 `-3x^10`）、`8 vs 6`（1，建立 `2x^8`）、`0 vs 6`（-1，建立 `10x^6`）、`0 vs 0`（0，係數和為 0 不建立），結果為 `11x^14 − 3x^10 + 2x^8 + 10x^6`（2.5 分）。(2) 最差情況：係數加法最多 `min(m, n)` 次、指數比較最多 `m + n − 1` 次、新節點最多 `m + n` 個，總時間複雜度 O(m + n)（2.5 分）。




15. **帶標頭節點之環狀鏈結串列多項式表示法與優勢分析（單元 4）**
* **參考重點**：(1) 正確畫出零多項式（標頭節點 `link` 指回自己）與 `3x^14 + 2x^8 + 1` 的環狀結構（2 分）。(2) 標頭節點 `coef` 無關緊要、`expon` 設為 -1 作為走訪終止哨兵；加入標頭節點後 `cerase` 不需檢查 `*ptr` 是否為空即可統一在 O(1) 清除（3 分）。




16. **追蹤帶標頭節點之環狀多項式加法（單元 4）**
* **參考重點**：初始 `a` 指向 `5x^2`（`expon=2`），`b` 繞回 B 的標頭節點（`expon=-1`）。第 1 次：`COMPARE(2, -1) = 1`，執行 `case 1` 附加 `5x^2`，`a` 移回 A 的標頭節點（`expon=-1`）。第 2 次：`COMPARE(-1, -1) = 0`，進入 `case 0` 且 `starta == a` 成立，設 `done = TRUE` 結束迴圈，最後 `lastd→link = d`，回傳含標頭節點與 `5x^2` 的環狀串列（5 分）。




17. **環狀鏈結串列的前端與尾端 O(1) 插入操作（單元 4）**
* **參考重點**：(1) 正確撰寫 `insert_front`：若 `IS_EMPTY(*ptr)` 則 `*ptr = node; node→link = node;`；否則 `node→link = (*ptr)→link; (*ptr)→link = node;`（3 分）。(2) 改為 `insert_rear` 只需在 `else` 最後加上 `*ptr = node;`（更新尾指標指向新插入的尾節點）（2 分）。




18. **可用空間串列的 get_node 與 ret_node 實作（單元 5）**
* **參考重點**：完整撰寫 `get_node`（若 `avail` 非空取前端節點並更新 `avail = avail→link`，否則 `malloc`）與 `ret_node`（`ptr→link = avail; avail = ptr;`）（3.5 分）；說明兩者皆僅操作 `avail` 前端，時間複雜度皆為 O(1)（1.5 分）。




19. **環狀鏈結串列的 O(1) 清除演算法指標追蹤（單元 5）**
* **參考重點**：(1) `temp = (*ptr)→link` 記住環狀串列首節點，`(*ptr)→link = avail` 將原尾節點接到 `avail` 前端，`avail = temp` 更新可用串列開頭，`*ptr = NULL` 清空原指標；僅執行固定 4 步指標修改，故為 O(1)（3 分）。(2) 非環狀 chain 若只有頭指標，無法在 O(1) 取得最後一個節點去連接 `avail`，必須走訪 O(n) 至尾端（2 分）。




20. **鏈結稀疏矩陣的結構圖示與節點數計算（單元 6）**
* **參考重點**：(1) `max(4, 4) + 1 = 5` 個 `head node`（含主標頭節點），`5` 個 `entry node`（2 分）。(2) Row 1 環狀串列：`hdnode[1] → (1,0,12) → (1,1,5) → hdnode[1]`（沿 `right`）；Column 1 環狀串列：`hdnode[1] → (1,1,5) → (2,1,-4) → hdnode[1]`（沿 `down`）（3 分）。




21. **鏈結稀疏矩陣中 union 結構設計原理分析（單元 6）**
* **參考重點**：(1) 因同一列／行的環狀串列會同時串接 `head node` 與 `entry node`，設計為同一型別可讓 `down` 與 `right` 指標統一指向 `matrix_pointer`（2.5 分）。(2) `union u` 在 `head node` 時存 `next`（串接下一個標頭節點），在 `entry node` 時存 `entry`（`row, col, value`），兩者互斥使用，共用記憶體可大幅節省空間（2.5 分）。




22. **追蹤 mread 建立鏈結稀疏矩陣的過程（單元 6）**
* **參考重點**：(1) `current_row` 追蹤目前處理的列號，`last` 指向該列最後加入的節點；當讀入的 `row > current_row` 時，執行 `last→right = hdnode[current_row]` 封閉上一列，並切換 `current_row = row; last = hdnode[row]`（2.5 分）。(2) 讀入期間暫用 `hdnode[col]→u.next` 記錄該行目前最後節點以 O(1) 接在 `down` 之後；全部讀完後再用迴圈封閉各行（`hdnode[i]→u.next→down = hdnode[i]`）並將所有 `hdnode` 透過 `u.next` 串成環狀（2.5 分）。




23. **稀疏矩陣釋放函數 merase 的時間複雜度與 O(1) 單列釋放改進（單元 6）**
* **參考重點**：(1) 第一個 `for` 迴圈僅執行 `num_rows` 次，當 `num_cols > num_rows` 時，編號 `num_rows` 至 `num_cols − 1` 的標頭節點尚未釋放，故需第二個 `while (y != *node)` 釋放剩餘標頭節點（2.5 分）。(2) 單一列（含標頭節點 `head`）沿 `right` 形成環狀串列，可令 `temp = head→right; head→right = avail; avail = temp;`（需注意 `avail` 串接欄位統一使用 `right`），即可在 O(1) 時間內將整列歸還 `avail`（2.5 分）。




24. **等價關係定義與兩階段等價類演算法之 Phase 1 追蹤（單元 7）**
* **參考重點**：(1) 反身性（x ≡ x）、對稱性（若 x ≡ y 則 y ≡ x）、遞移性（若 x ≡ y 且 y ≡ z 則 x ≡ z）（2 分）。(2) Phase 1 結果：`seq[0]: 2 → 4 → NULL`、`seq[1]: 3 → NULL`、`seq[2]: 0 → NULL`、`seq[3]: 5 → 1 → NULL`、`seq[4]: 7 → 0 → NULL`、`seq[5]: 3 → NULL`、`seq[6]: NULL`、`seq[7]: 4 → NULL`（3 分）。




25. **追蹤等價類演算法之 Phase 2 堆疊運作過程（單元 7）**
* **參考重點**：`i = 0` 時輸出 `0`（`out[0]=FALSE`），走訪 `seq[0]` 依序輸出 `2`（推入堆疊，現為 `2`）與 `4`（推入堆疊，現為 `4 → 2`）；接著彈出 `4` 走訪 `seq[4]` 發現 `0` 已輸出；再彈出 `2` 走訪 `seq[2]` 發現 `0` 已輸出；堆疊為空結束，第一個等價類輸出順序為 `0, 2, 4`（5 分）。




26. **等價類演算法的時空複雜度與原地堆疊技巧分析（單元 7）**
* **參考重點**：(1) Phase 1 初始化陣列 O(n)、讀入 m 組配對各建 2 節點 O(m)，時間 O(m + n)，空間 O(m + n)（2 分）。(2) Phase 2 中 `out[i]` 確保每個元素只進入外層 `if` 一次，且 `seq` 中總共只有 `2m` 個節點，每個節點最多被走訪與入棧／出棧一次，故總時間為線性 O(m + n)（1.5 分）。(3) 直接利用即將捨棄的 `seq` 節點，透過 `y = x→link; x→link = top; top = x; x = y;` 原地串接成堆疊，零額外 `malloc`（1.5 分）。




27. **雙向鏈結串列結構宣告與雙向指標恆等式（單元 8）**
* **參考重點**：(1) `typedef struct node *node_pointer; typedef struct node { node_pointer llink; element item; node_pointer rlink; };`（2 分）。(2) 正確繪製空串列（標頭節點 `llink` 與 `rlink` 皆指自己）與兩節點雙向環狀圖示（2 分）。(3) 恆等式：`ptr == ptr→llink→rlink == ptr→rlink→llink`（1 分）。




28. **雙向環狀鏈結串列的插入函數 dinsert 實作與指標順序驗證（單元 8）**
* **參考重點**：寫出 `newnode→llink = node; newnode→rlink = node→rlink; node→rlink→llink = newnode; node→rlink = newnode;` 並逐行說明 4 個指標意義（3.5 分）；當串列為空時 `node→rlink == node`，執行後 `newnode→llink = node; newnode→rlink = node; node→llink = newnode; node→rlink = newnode;`，自然形成合法雙向環狀串列，無需特例判斷（1.5 分）。




29. **雙向環狀鏈結串列的刪除函數 ddelete 實作與安全性檢查（單元 8）**
* **參考重點**：寫出 `if (node == deleted) printf(...); else { deleted→llink→rlink = deleted→rlink; deleted→rlink→llink = deleted→llink; free(deleted); }`（2.5 分）。(1) 標頭節點是串列的固定入口與空串列基準，若誤刪會導致外部頭指標變成迷途指標並失去空串列判斷依據（1.5 分）。(2) 修改左鄰居的 `rlink` 與右鄰居的 `llink` 共 2 個指標，時間複雜度為 O(1)（1 分）。




30. **鏈結串列各種變形結構的綜合比較與適用情境分析（單元 8）**
* **參考重點**：(1) 僅知 `p` 刪除：單向 chain、無標頭環狀、有標頭環狀皆需從頭走訪找前驅（O(n)），唯有雙向環狀可直接透過 `p→llink` 在 O(1) 刪除（1.5 分）。(2) 搭配 `avail` 清除整條串列：單向 chain 無尾指標需走訪 O(n)，三種環狀串列皆可在 O(1) 併入 `avail`（1.5 分）。(3) 邊界條件：無標頭串列在空串列／首尾增刪須特判；加入標頭節點（尤其雙向環狀含標頭節點）可統一所有插入刪除操作（1 分）。(4) 空間開銷：前 3 種每節點 1 個指標，雙向環狀每節點需 2 個指標（`llink` 與 `rlink`）（1 分）。