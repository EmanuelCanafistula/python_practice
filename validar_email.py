def clean_email_list(emails):
    # Escreva seu código abaixo
    valid_emails = map(lambda x: x.lower().strip(), emails)
    valid_emails = filter(lambda x: x.count("@") == 1 and "@" in x and x[0] != "@" and x[-1] != "@", valid_emails)
    
    return list(valid_emails)

print(clean_email_list(["Test@EXAMPLE.com", " invalid.email", " user@domain@.com", "  space@email.com  ", " valid@domain.com"]))
