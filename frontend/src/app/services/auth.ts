import { Service, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Service()
export class Auth {
  private http = inject(HttpClient);
  login(username: string, password: string) {
    return this.http.post<{ token: string }>('http://localhost:8000/api/login/', {
      username,
      password,
    });
  }
  saveToken(token: string, remember: boolean) {
    if (remember) {
      localStorage.setItem('token', token);
    } else {
      sessionStorage.setItem('token', token);
    }
  }
  signup(username: string, email: string, password: string, password2: string) {
    return this.http.post('http://localhost:8000/api/register/', {
      username,
      email,
      password,
      password2,
    });
  }
}
