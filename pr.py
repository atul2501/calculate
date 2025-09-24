from utils.func import add,subtract,multiplucation



if __name__=='__main__':
	print("this is calculator code")
	print("made by Atul")
	print("Please select one :' add,subtract,multiplucation ' ")

	while True:

		operation=input("enter your operation :-  ").strip().lower()


		if operation=='add':
			a=int(input("enter your first number : "))
			b=int(input("enter your second number : "))
			print(add(a,b))

		elif operation=='subtract':
			a=int(input("enter your first number : "))
			b=int(input("enter your second number : "))
			print(subtract(a,b))

		elif operation=='multiplucation':
			a=int(input("enter your first number : "))
			b=int(input("enter your second number : "))
			print(multiplucation(a,b))

		elif operation=='exit':
			print("Exiting calculator... Goodbye")
			break

		else :
			print('there is an error in code')
