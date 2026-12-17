import { Component, inject,signal } from '@angular/core';
import { ReactiveFormsModule, FormGroup, FormControl } from '@angular/forms';
import { Auth } from '../../services/auth';
import {Router} from '@angular/router';
import {RouterLink} from '@angular/router';

@Component({
  imports: [ReactiveFormsModule,RouterLink],
  selector: 'app-login',
  styleUrl: './login.css',
  templateUrl: './login.html',
})
export class Login {
  private auth = inject(Auth);
  private  router=inject(Router);
  errorMessage=signal('');
  loginForm = new FormGroup({
    username: new FormControl(''),
    password: new FormControl(''),
    rememberMe: new FormControl(false),
  });

  onSubmit() {
    this.errorMessage.set('');
    const username = this.loginForm.value.username ?? '';
    const password = this.loginForm.value.password ?? '';
    this.auth.login(username, password).subscribe({
      next: (response) => {
        this.auth.saveToken(response.token, this.loginForm.value.rememberMe ?? false);
        this.router.navigate(['/home']);
      },
      error: () => {
        this.errorMessage.set('Wrong username or password.');

      },
    });
  }
}
