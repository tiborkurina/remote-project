def loginuser(email,password):
    logs('prihlasujem usera...')
    validateEmail(email)
    checkpassword(password)
    return True

def validateEmail(email):
    logs("Bezpecne validujem email...")    # business body
    return email
