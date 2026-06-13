import mysql.connector as ms

#Login Page
user={'abc':'abc@123', 'xyz':'xyz@456', 'pqr':'Password'}

def Login():
    print('======Login======')
    u_name=input('Enter Username: ')
    Pass=input('Enter Password: ')
    if u_name in user and user[u_name]==Pass:
        con=ms.connect(host='localhost',user='root',password='',use_pure=True)
        print('Login Successful!!!')
        
        #Creating cursor object
        cu=con.cursor()

        #creating database
        cu.execute('Create database if not exists library')
        cu.execute('Use library')

        #create table stocks
        cu.execute('Create table if not exists Stocks ( B_Id int, B_Name varchar(30), B_Auth varchar(50), qty int)')

        # create table: Mem_Management
        cu.execute('Create table if not exists Mem_Mng ( M_Id int, M_Name varchar(30), Card_IssueD char(10))')

        #create table Book_Issue
        cu.execute('Create table if not exists Book_Issue ( M_Id int, B_Id int, B_Name varchar(30), Issue_Date  char(10), Return_Date char(10), LateReturn_Fine int)')

        def Stk():
            #inserting into stocks
            def Stk_ins():
                n=int(input('No of books to be inserted: '))
                S_LB=[]
                for i in range(n):
                    B_id=int(input('Book_id: '))
                    B_name=input('Book_name: ')
                    B_auth=input('Author: ')
                    Qty=int(input('Qty: '))
                    S_B=(B_id, B_name, B_auth, Qty)
                    S_LB.append(S_B)
                S='insert into Stocks(B_Id, B_Name, B_Auth, qty) values("%s","%s","%s","%s")'
                cu.executemany(S,S_LB)
                con.commit()

            #Search in stocks
            def Stk_search():
                print('~~~~~Search from Field~~~~~ \n 1. Book Id \n 2. Book Name \n 3.Author \n 4. Qty')
                s_on=int(input('Search From: '))
                if s_on==1:
                    s_val=int(input('Book Id: '))
                    s_v=(s_val,)
                    sQ='select * from Stocks where B_Id= "%s"'
                    cu.execute(sQ,s_v)
                elif s_on==2:
                    s_val=input('Book Name: ')
                    s_v=(s_val,)
                    sQ='select * from Stocks where B_Name= "%s"'
                    cu.execute(sQ,s_v)
                elif s_on==3:
                    s_val=input('Book Author: ')
                    s_v=(s_val,)
                    sQ='select * from Stocks where B_Auth= "%s"'
                    cu.execute(sQ, s_v)
                elif s_on==4:
                    s_val=int(input('Qty: '))
                    s_v=(s_val,)
                    sQ='select * from Stocks where qty= "%s"'
                    cu.execute(sQ, s_v)
                else:
                    print('INVALID INPUT!!!!')
                    
                x=cu.fetchall()
                for i in x:
                    print(i)

            # Edit in Stocks
            def Stk_Edit():
                print('1. Update \n 2. Delete')
                e_fxn=int(input('Operation to be performed: '))
                if e_fxn==1:
                    print(' 1. Book_Id \n 2. Book_Name \n 3. Author \n 4. Qty')
                    fld_n=int(input('Information to be updated: '))
                    
                    if fld_n==1:
                        M_Id=int(input('Book Id: '))
                        upd_n=int(input('Updated Book Id: '))
                        u_val=(upd_n,M_Id)
                        upd='Update Stocks set B_Id= "%s" where B_Id= "%s"'
                        cu.execute(upd,u_val)
                        con.commit()
                        
                    elif fld_n==2:
                        M_Id=int(input('Book Id: '))
                        upd_n=input('Updated Book Name: ')
                        u_val=(upd_n,M_Id)
                        upd='Update Stocks set B_Name= "%s" where B_Id= "%s"'
                        cu.execute(upd,u_val)
                        con.commit()

                    elif fld_n==3:
                        M_Id=int(input('Book Id: '))
                        upd_n=input('Updated Author: ')
                        u_val=(upd_n,M_Id)
                        upd='Update Stocks set B_Auth= "%s" where B_Id= "%s"'
                        cu.execute(upd,u_val)
                        con.commit()

                    elif fld_n==4:
                        M_Id=int(input('Book Id: '))
                        upd_n=int(input('Updated Qty: '))
                        u_val=(upd_n,M_Id)
                        upd='Update Stocks set qty= "%s" where B_Id= "%s"'
                        cu.execute(upd,u_val)
                        con.commit()
                        
                elif e_fxn==2:
                    b_n=input('Book Name to be deleted: ')
                    b_val=(b_n,)
                    d='Delete from Stocks where B_Name="%s"'
                    cu.execute(d,b_val)
                    con.commit()

                
            print(' ~~~~~Operation to perform~~~~~ \n 1. Insert \n 2. Search \n 3. Edit \n 4. Back to Home')
            s=int(input('Enter Operation to perform: '))
            if s==1:
                Stk_ins()
                Stk()
            elif s==2:
                Stk_search()
                Stk()
            elif s==3:
                Stk_Edit()
                Stk()
            elif s==4:
                Home()
            else:
                print('Invalid Input')
                Stk()

        def MemMng():
            #inserting into Mem_Management
            def MemMng_ins():
                n=int(input('No of records to be inserted: '))
                for i in range(n):
                    M_id=int(input('Member_id: '))
                    M_name=input('Member: ')
                    C_IssueDate=input('Date of Library Card Issue: ')
                    M_B=(M_id, M_name, C_IssueDate)
                    M='insert into Mem_Mng( M_Id, M_Name, Card_IssueD) values("%s","%s","%s")'
                    cu.execute(M,M_B)
                con.commit()

            #select from Mem_Management
            def Mem_search(): 
                print('~~~~~Search By Field:~~~~~ \n 1. Member Id \n 2. Member \n 3. IssueDate')
                m_on=int(input('Search From: '))
                j=0
                if m_on==1:
                    j=1
                    m_val=int(input('Member Id: '))
                    m_v=(m_val,)
                    m_Q='select * from Mem_Mng where M_Id= "%s"'
                    cu.execute(m_Q, m_v)
                elif m_on==2:
                    j=1
                    m_val=input('Member Name: ')
                    m_v=(m_val,)
                    m_Q='select * from Mem_Mng where M_Name= "%s"'
                    cu.execute(m_Q, m_v)
                #No Output
                elif m_on==3:
                    j=1
                    m_val=input('Card Issue Date: ')
                    m_v=(m_val,)
                    m_Q='select * from Mem_Mng where Card_IssueD= "%s"'
                    cu.execute(m_Q, m_v)
                    
                else:
                    print('INVALID INPUT!!!!')

                if j==1:
                    x=cu.fetchall()
                    for i in x:
                        print(i)

            # Edit in Mem_Management
            def Mem_Edit():
                print('1. Update \n 2. Delete')
                e_fxn=int(input('Operation to be performed: '))
                if e_fxn==1:
                    print('1. Member Id \n 2. Member \n 3. IssueDate')
                    fld_n=int(input('Information to be updated: '))
                    
                    if fld_n==1:
                        M_Id=int(input('Member Id of Borrower: '))
                        upd_n=int(input('Updated Member Id: '))
                        u_val=(upd_n,M_Id)
                        upd='Update Mem_Mng set M_Id= "%s" where M_Id= "%s"'
                        cu.execute(upd,u_val)
                        con.commit()
                        
                    elif fld_n==2:
                        M_Id=int(input('Member Id of Borrower: '))
                        upd_n=int(input('Updated Member Name: '))
                        u_val=(upd_n,M_Id)
                        upd='Update Mem_Mng set M_Name= "%s" where M_Id= "%s"'
                        cu.execute(upd,u_val)
                        con.commit()

                    elif fld_n==3:
                        Mem_Id=int(input('Member Id: '))
                        upd_n=input('Updated information: ')
                        m_val=(upd_n,Mem_Id)
                        upd='Update Mem_Mng set Card_IssueD="%s" where M_Id="%s"'
                        cu.execute(upd,m_val)
                        con.commit()

                    else:
                        print('Invalid Input')
                    
                elif e_fxn==2:
                    b_n=input('Member to be deleted: ')
                    b_val=(b_n,)
                    d='delete from Mem_Mng where M_Name= "%s"'
                    cu.execute(d,b_val)
                    con.commit()

            print(' ~~~~~Operation to perform~~~~~ \n 1. Insert \n 2. Search \n 3. Edit \n 4. Back to Home')
            s=int(input('Enter Operation to perform: '))
            if s==1:
                MemMng_ins()
                MemMng()
            elif s==2:
                Mem_search()
                MemMng()
            elif s==3:
                Mem_Edit()
                MemMng()
            elif s==4:
                Home()
            else:
                print('Invalid Input')


        def BookIssue():
            # Insert into Book Issue Management
            def BookIssue_ins():
                n=int(input('No of members issuing books: '))
                for i in range(n):
                    M_id=int(input('Member_id: '))
                    B_name=input('Book_name: ')
                    Iss_Date=input('Date of Issue: ')
                    Ret_Date=input('Return Date: ')
                    B_L=(M_id,B_Id, B_name, Iss_Date, Ret_Date)
                    B='insert into Book_Issue(M_Id,B_Id, B_Name, Issue_Date , Return_Date) values("%s","%s","%s","%s","%s")'
                    cu.execute(B,B_L)
                con.commit()

            #select from Book Issue Management
            def BookIssue_search(): 
                print('~~~~~Search By Field:~~~~~ \n 1. Member Id \n 2. Book Id \n 3. Book Name \n 4. Issue Date')
                b_on=int(input('Search From: '))
                if b_on==1:
                    b_val=int(input('Member Id: '))
                    b_v=(b_val,)
                    b_Q='select * from Book_Issue where M_Id= %s'
                    cu.execute(b_Q, b_v)
                    
                elif b_on==2:
                    b_val=int(input('Book Id: '))
                    b_v=(b_val,)
                    b_Q='select * from Book_Issue where B_Id= %s'
                    cu.execute(b_Q, b_v)
                    
                elif b_on==3:
                    b_val=input('Book Name: ')
                    b_v=(b_val,)
                    b_Q='select * from Book_Issue where B_Name= "%s"'
                    cu.execute(b_Q, b_v)
                    
                elif b_on==4:
                    b_val=input('Book Issue Date: ')
                    b_v=(b_val,)
                    b_Q='select * from Book_Issue where Card_IssueD= "%s"'
                    cu.execute(b_Q, b_v)

                else:
                    print('INVALID INPUT!!!!')
                    
                x=cu.fetchall()
                for i in x:
                    print(i)

            # Edit in Book Issue Management
            def BookIssue_Edit():
                print(' 1. Update \n 2. Delete')
                B_fxn=int(input('Operation to be performed: '))
                if B_fxn==1:
                    print(' 1. Member Id \n 2. Book Id \n 3. Book Name \n 4. Issue Date \n 5. Return Date \n 6. Fine ')
                    fld_n=int(input('Information to be updated: '))
                    if fld_n==1:
                        M_Id=int(input('Member Id of Borrower: '))
                        upd_n=int(input('Updated Member Id: '))
                        u_val=(upd_n,M_Id)
                        upd='Update Book_Issue set M_Id= "%s" where M_Id=%s'
                        cu.execute(upd,u_val)
                        con.commit()

                    elif fld_n==2:
                        M_Id=int(input('Member Id of Borrower: '))
                        upd_n=int(input('Updated Book Id: '))
                        u_val=(upd_n,M_Id)
                        upd='Update Book_Issue set B_Name= "%s" where M_Id=%s'
                        cu.execute(upd,u_val)
                        con.commit()
                        
                    elif fld_n==3:
                        M_Id=int(input('Member Id of Borrower: '))
                        upd_n=int(input('Updated Book Name: '))
                        u_val=(upd_n,M_Id)
                        upd='Update Book_Issue set B_Name= "%s" where M_Id=%s'
                        cu.execute(upd,u_val)
                        con.commit()
                        
                    elif fld_n==4:
                        M_Id=int(input('Member Id of Borrower: '))
                        upd_n=input('Updated Issue Date: ')
                        u_val=(upd_n,M_Id)
                        upd='Update Book_Issue set Issue_Date= "%s" where M_Id=%s'
                        cu.execute(upd,u_val)
                        con.commit()
                        
                    elif fld_n==5:
                        M_Id=int(input('Member Id of Borrower: '))
                        upd_n=input('Updated Return Date: ')
                        u_val=(upd_n,M_Id)
                        upd='Update Book_Issue set Return_Date= "%s" where M_Id=%s'
                        cu.execute(upd,u_val)
                        con.commit()
                        
                    elif fld_n==6:
                        M_Id=int(input('Member Id of Borrower: '))
                        upd_n=int(input('Updated Fine: '))
                        u_val=(upd_n,M_Id)
                        upd='Update Book_Issue set LateReturn_Fine= "%s" where M_Id=%s'
                        cu.execute(upd,u_val)
                        con.commit()
                    
                elif B_fxn==2:
                    b_n=int(input('M_Id to be deleted: '))
                    b_val=(b_n,)
                    d='delete from Book_Issue where M_Id= %s'
                    cu.execute(d,b_val)
                    con.commit()

            print(' ~~~~~Operation to perform~~~~~ \n 1. Insert \n 2. Search \n 3. Edit \n 4. Back to Home')
            s=int(input('Enter Operation to perform: '))
            if s==1:
                BookIssue_ins()
                BookIssue()
            elif s==2:
                BookIssue_search()
                BookIssue()
            elif s==3:
                BookIssue_Edit()
                BookIssue()
            elif s==4:
                Home()
            else:
                print('Invalid Input')
            
        #Main Menu
        def Home():
            print('~~~~~~~~Main Menu~~~~~~~~ \n 1. Stocks Management \n 2. Members Management \n 3. Book Issue Management')
            t=int(input('Table to go to: '))
            if t==1:
                Stk()
            elif t==2:
                MemMng()
            elif t==3:
                BookIssue()
            else:
                print('Invalid Input')
        Home()

    else:
        print('Invalid Credentials!!!')
        Login()

#Login Function Call
Login()
